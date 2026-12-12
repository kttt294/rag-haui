<!-- PAGE pdf=1 book=NA -->
HOÀNG MINH SƠN

# MẠNG TRUYỀN THÔNG CÔNG NGHIỆP

NHÀ XUẤT BẢN KHOA HỌC VÀ KỸ THUẬT

<!-- PAGE pdf=2 book=NA -->
HOÀNG MINH SƠN

# MẠNG TRUYỀN THÔNG CÔNG NGHIỆP

*(In lần thứ 3, có chỉnh sửa và bổ sung)*

NHÀ XUẤT BẢN KHOA HỌC VÀ KỸ THUẬT
HÀ NỘI – 2006

<!-- PAGE pdf=3 book=NA -->
- Chịu trách nhiệm xuất bản: PGS.TS. Tô Đăng Hải
- Biên tập: Nguyễn Thị Ngọc Khuê
- Trình bày và chế bản: Tác giả
- Vẽ bìa: Trần Thắng

Mã số: $\dfrac{6T6.5}{KHKT - 2005}\ 150 - 233.4 - 7/11/2005$

---

In 800 cuốn khổ 16 x 24 cm, tại Công ty in Hàng không.
Giấy phép số: 150 – 233.4 – 7/11/2005.
In xong và nộp lưu chiểu tháng 12/2005.

<!-- PAGE pdf=4 book=NA -->
# Lời nói đầu

Tốc độ phát triển nhanh chóng của công nghệ vi điện tử, kỹ thuật truyền thông và công nghệ phần mềm trong những năm gần đây đã tạo sự chuyển biến cơ bản trong hướng đi cho các giải pháp tự động hóa công nghiệp. Xu hướng phân tán, mềm hóa và chuẩn hóa là ba trong nhiều điểm đặc trưng cho sự thay đổi này. Những xu hướng mới đó không nằm ngoài mục đích giảm giá thành giải pháp và nâng cao chất lượng hệ thống. Sự ứng dụng rộng rãi các hệ thống mạng truyền thông công nghiệp, đặc biệt các hệ thống bus trường, là một ví dụ tiêu biểu.

"Mạng truyền thông công nghiệp" cũng như "Công nghệ bus trường" không phải là một lĩnh vực kỹ thuật hoàn toàn mới, mà thực chất là các công nghệ được kế thừa, chắt lọc và phát triển từ kỹ thuật truyền thông nói chung cho phù hợp với các yêu cầu trong công nghiệp. Điều này thể hiện ở chỗ, mỗi một người hoạt động trong lĩnh vực điều khiển - tự động hóa đều cũng đã biết ít nhiều về nó, có thể nói về nó, ngay cả khi chưa đọc một cuốn sách cụ thể nào về mạng truyền thông công nghiệp, về công nghệ bus trường. Từ hơn một thập kỷ nay, công nghệ bus trường đã trở nên không thể thiếu được trong các hệ thống điều khiển và giám sát hiện đại. Song, thực tế người sử dụng trong công nghiệp thường gặp phải hàng loạt các vấn đề khác nhau - mặc dù rất cơ bản - nhưng không được đề cập ở các tài liệu thuộc lĩnh vực mạng truyền thông phổ thông (mạng máy tính, mạng viễn thông).

Vấn đề đặt ra trước tiên khi xây dựng một giải pháp tự động hóa không còn là nên hay không nên, mà là lựa chọn hệ thống mạng truyền thông nào cho phù hợp với yêu cầu và nhiệm vụ của ứng dụng thực tế. Ví dụ, giải pháp bus trường nào có thể thỏa mãn yêu cầu về cấu trúc hệ thống và tính năng thời gian thực của ứng dụng? Hơn nữa, để so sánh hai hệ thống phải dựa trên cơ sở kỹ thuật nào? Tiếp theo là bài toán đặt cấu hình, tham số và đưa hệ thống đi vào vận hành. Chậm nhất là khi các đèn báo lỗi trên các module đỏ hàng loạt, người làm công việc tích hợp hệ thống sẽ thấy rằng không thể tìm thấy một cách nhanh chóng lời giải thích thỏa đáng ở các tài liệu hướng dẫn cũng như qua đường dây hỗ trợ nóng của nhà cung cấp thiết bị mạng.

Cuốn sách được xây dựng trên cơ sở nội dung bài giảng cho sinh viên những năm cuối của ngành Điều khiển Tự động (ĐHBK Hà Nội), một mặt

<!-- PAGE pdf=5 book=NA -->
nhằm đáp ứng yêu cầu cấp thiết về giáo trình trong nhà trường, mặt khác nhằm mục đích cung cấp thông tin cập nhật cho đông đảo giới bạn đọc quan tâm tới lĩnh vực này. Cuốn sách là tài liệu tự học và tham khảo cho các sinh viên các trường đại học kỹ thuật, các học viên cao học và các kỹ sư làm việc trong lĩnh vực tích hợp hệ thống.

Trong khuôn khổ có hạn của cuốn sách, việc chọn lọc và trình bầy nội dung để phù hợp với nhiều nhóm bạn đọc khác nhau quả thật không dễ dàng. Theo quan điểm của tác giả thì phần kỹ thuật cơ bản đóng vai trò quan trọng hơn cả, bởi vì nó là nền tảng cho mọi công nghệ khác nhau. Phần trình bày về các hệ thống bus trường tiêu biểu được biên soạn dựa theo xu hướng ứng dụng trong nước, giúp bạn đọc hiểu sâu hơn phần kỹ thuật cơ bản và nhanh chóng nắm được thông tin cô đọng về một hệ thống chỉ qua ít trang sách mà không phải mất công tìm tòi trong các tài liệu chuẩn. Về mặt thuật ngữ, còn nhiều khái niệm mới chưa được thống nhất trong tiếng Việt, vì vậy tác giả sử dụng nguyên bản tiếng Anh kèm theo lời giải thích.

Tác giả chân thành cám ơn chị Phan Xuân Minh và anh Nguyễn Doãn Phước - những người đã luôn "gây sức ép" với tác giả để hoàn thành cuốn sách.

Trong khi hoàn thành ấn bản lần đầu tiên của cuốn sách, tác giả đã cố gắng rất nhiều trong việc biên soạn nội dung và cách trình bày, tuy vậy không tránh khỏi những thiếu sót, bất cập. Với mong muốn cuốn sách sẽ ngày càng được hoàn thiện trong các lần tái bản sau để phục vụ tốt hơn nữa yêu cầu bạn đọc, tác giả mong nhận được những góp ý sửa đổi hay bổ sung. Các ý kiến phản hồi xin gửi về:

Trường Đại học Bách khoa Hà Nội  
Khoa Điện, Bộ môn Điều khiển Tự động.  
Số 1 Đại Cồ Việt - Hà Nội  
email: hoang-m-son@mail.hut.edu.vn

hoặc

Nhà xuất bản Khoa học và Kỹ thuật  
70 Trần Hưng Đạo - Hà Nội

*Hà Nội, tháng Tư năm 2001*

*Tác giả*

<!-- PAGE pdf=6 book=NA -->
# Về lần xuất bản thứ hai

Từ những kinh nghiệm sử dụng cuốn sách làm tài liệu tham khảo cho các chương trình đào tạo Cao học, Đại học, Cao đẳng, các khóa đào tạo Tự động hóa nâng cao cho các kỹ sư bên ngoài, cũng như từ những ý kiến đóng góp của đông đảo bạn đọc, tác giả thấy cần phải có một số thay đổi về mặt cấu trúc, nội dung và hình thức trình bày trong lần xuất bản này. Vai trò của mạng truyền thông công nghiệp được tách riêng thành một mục trong chương mở đầu và bổ sung thêm một số lời bình luận chi tiết. Phần lớn của chương 4 cũ "Các thành phần hệ thống mạng" được chuyển lên thành chương 3 với cùng tên, phần còn lại được bổ sung một số chủ đề khác để thành một chương mới với tiêu đề "Một số vấn đề về tích hợp hệ thống".

Sau khi ấn bản đầu tiên của cuốn sách ra đời vào đầu năm 2001, đến nay lĩnh vực truyền thông công nghiệp đã có những bước phát triển mới, mạnh mẽ. Đặc biệt, ảnh hưởng của chuẩn IEC 61158 cùng với sự lên ngôi của các công nghệ xung quanh mạng Ethernet và Foundation Fieldbus đã làm thay đổi một số quan điểm về kiến trúc cũng như giải pháp hệ thống. Lần tái bản này phản ánh xu hướng phát triển đó. Bên cạnh việc đưa thêm hai công nghệ mạng nói trên vào chương "Các hệ thống bus tiêu biểu", phần giới thiệu về PROFIBUS cũng được cập nhật và chỉnh sửa khá nhiều. Hầu hết các nội dung còn lại trong cuốn sách cũng được duyệt lại và sửa lỗi, nhiều đoạn văn được diễn đạt lại cho chính xác và dễ hiểu hơn, một số thuật ngữ được chỉnh sửa cho quen thuộc và nhất quán.

Về mặt hình thức, bạn đọc cũng có thể nhận thấy một vài cải tiến đáng kể. Các phông chữ mới theo chuẩn Unicode được đưa vào sử dụng có chất lượng tốt hơn rất nhiều, trong khi không hề làm tăng số trang với nội dung cũ.

Cuối cùng, tác giả xin chân thành cảm ơn đông đảo bạn đọc đã có những ý kiến phản hồi, những lời bình luận và góp ý quí báu cho cuốn sách được hoàn thiện hơn.

*Hà Nội, Xuân 2004*

<!-- PAGE pdf=7 book=NA -->
# MỤC LỤC

- Danh mục hình vẽ — ix
- Chương 1: Mở đầu — 1
  - 1.1 Mạng truyền thông công nghiệp là gì? — 1
  - 1.2 Vai trò của mạng truyền thông công nghiệp — 2
  - 1.3 Phân loại và đặc trưng các hệ thống MCN — 4
  - 1.4 Về nội dung cuốn sách — 9
  - 1.5 Ghi chú và tài liệu tham khảo — 9
- Chương 2: Cơ sở kỹ thuật — 11
  - 2.1 Các khái niệm cơ bản — 11
    - 2.1.1 Thông tin, dữ liệu và tín hiệu — 11
    - 2.1.2 Truyền thông, truyền dữ liệu và truyền tín hiệu — 15
    - 2.1.3 Tính năng thời gian thực — 19
  - 2.2 Chế độ truyền tải — 20
    - 2.2.1 Truyền bit song song và truyền bit nối tiếp — 21
    - 2.2.2 Truyền đồng bộ và không đồng bộ — 22
    - 2.2.3 Truyền một chiều và truyền hai chiều — 23
    - 2.2.4 Truyền tải dải cơ sở, dải mang và dải rộng — 24
  - 2.3 Cấu trúc mạng - Topology — 26
    - 2.3.1 Cấu trúc bus — 27
    - 2.3.2 Cấu trúc mạch vòng (tích cực) — 29
    - 2.3.3 Cấu trúc hình sao — 31
    - 2.3.4 Cấu trúc cây — 32
  - 2.4 Kiến trúc giao thức — 33
    - 2.4.1 Dịch vụ truyền thông — 33
    - 2.4.2 Giao thức — 35
    - 2.4.3 Mô hình lớp — 38
    - 2.4.4 Kiến trúc giao thức OSI — 39
    - 2.4.5 Kiến trúc giao thức TCP/IP — 48
    - 2.4.6 Chuẩn MMS — 50
  - 2.5 Truy nhập bus — 54
    - 2.5.1 Đặt vấn đề — 54
    - 2.5.2 Chủ/tớ (Master/Slave) — 57
    - 2.5.3 TDMA — 59

<!-- PAGE pdf=8 book=NA -->
- 2.5.4 Token Passing — 60
    - 2.5.5 CSMA/CD — 62
    - 2.5.6 CSMA/CA — 65
  - 2.6 Bảo toàn dữ liệu — 66
    - 2.6.1 Đặt vấn đề — 66
    - 2.6.2 Bit chẵn lẻ (Parity bit) — 70
    - 2.6.3 Bit chẵn lẻ 2 chiều — 71
    - 2.6.4 CRC — 73
    - 2.6.5 Nhồi bit (Bit Stuffing) — 75
  - 2.7 Mã hóa bit — 76
    - 2.7.1 Các tiêu chuẩn trong mã hóa bit — 76
    - 2.7.2 NRZ, RZ — 78
    - 2.7.3 Mã Manchester — 79
    - 2.7.4 AFP — 79
    - 2.7.5 FSK — 80
  - 2.8 Kỹ thuật truyền dẫn — 80
    - 2.8.1 Phương thức truyền dẫn tín hiệu — 82
    - 2.8.2 RS-232 — 85
    - 2.8.3 RS-422 — 90
    - 2.8.4 RS-485 — 91
    - 2.8.5 MBP (IEC 1158-2) — 98
  - 2.9 Ghi chú và tài liệu tham khảo — 100
- Chương 3: Các thành phần hệ thống mạng — 102
  - 3.1 Phương tiện truyền dẫn — 102
    - 3.1.1 Đôi dây xoắn — 104
    - 3.1.2 Cáp đồng trục — 106
    - 3.1.3 Cáp quang — 107
    - 3.1.4 Vô tuyến — 111
  - 3.2 Giao diện mạng — 112
    - 3.2.1 Cấu trúc giao diện mạng — 112
    - 3.2.2 Ghép nối PLC — 115
    - 3.2.3 Ghép nối PC — 118
    - 3.2.4 Ghép nối vào/ra phân tán — 120
    - 3.2.5 Ghép nối các thiết bị trường — 121
  - 3.3 Phần mềm trong hệ thống mạng — 123
    - 3.3.1 Phần mềm giao thức — 123
    - 3.3.2 Phần mềm giao diện lập trình ứng dụng — 125
  - 3.4 Thiết bị liên kết mạng — 126

<!-- PAGE pdf=9 book=NA -->
- 3.4.1 Bộ lặp — 126
    - 3.4.2 Cầu nối — 128
    - 3.4.3 Router — 129
    - 3.4.4 Gateway — 130
  - 3.5 Các linh kiện mạng khác — 131
  - 3.6 Ghi chú và tài liệu tham khảo — 133
- Chương 4: Các hệ thống bus tiêu biểu — 134
  - 4.1 PROFIBUS — 134
    - 4.1.1 Kiến trúc giao thức — 135
    - 4.1.2 Cấu trúc mạng và kỹ thuật truyền dẫn — 136
    - 4.1.3 Truy nhập bus — 139
    - 4.1.4 Dịch vụ truyền dữ liệu — 140
    - 4.1.5 Cấu trúc bức điện — 142
    - 4.1.6 PROFIBUS-FMS — 144
    - 4.1.7 PROFIBUS-DP — 150
    - 4.1.8 PROFIBUS-PA — 157
    - 4.1.9 Ghi chú và tài liệu tham khảo — 160
  - 4.2 CAN — 161
    - 4.2.1 Kiến trúc giao thức — 161
    - 4.2.2 Cấu trúc mạng và kỹ thuật truyền dẫn — 162
    - 4.2.3 Cơ chế giao tiếp — 163
    - 4.2.4 Cấu trúc bức điện — 164
    - 4.2.5 Truy nhập bus — 168
    - 4.2.6 Bảo toàn dữ liệu — 169
    - 4.2.7 Mã hóa bit — 170
    - 4.2.8 Các hệ thống tiêu biểu dựa trên CAN — 170
    - 4.2.9 Ghi chú và tài liệu tham khảo — 173
  - 4.3 DeviceNet — 174
    - 4.3.1 Cơ chế giao tiếp — 174
    - 4.3.2 Mô hình đối tượng — 175
    - 4.3.3 Mô hình địa chỉ — 176
    - 4.3.4 Cấu trúc bức điện — 177
    - 4.3.5 Dịch vụ thông báo — 178
    - 4.3.6 Ghi chú và tài liệu tham khảo — 181
  - 4.4 Modbus — 182
    - 4.4.1 Cơ chế giao tiếp — 182
    - 4.4.2 Chế độ truyền — 184
    - 4.4.3 Cấu trúc bức điện — 186

<!-- PAGE pdf=10 book=NA -->
- 4.4.4 Bảo toàn dữ liệu — 189
    - 4.4.5 Modbus Plus — 190
    - 4.4.6 Ghi chú và tài liệu tham khảo — 192
  - 4.5 INTERBUS — 193
    - 4.5.1 Kiến trúc giao thức — 193
    - 4.5.2 Cấu trúc mạng và kỹ thuật truyền dẫn — 194
    - 4.5.3 Cơ chế giao tiếp — 196
    - 4.5.4 Cấu trúc bức điện — 199
    - 4.5.5 Dịch vụ giao tiếp — 200
    - 4.5.6 Ghi chú và tài liệu tham khảo — 201
  - 4.6 AS-i — 203
    - 4.6.1 Kiến trúc giao thức — 204
    - 4.6.2 Cấu trúc mạng và cáp truyền — 205
    - 4.6.3 Cơ chế giao tiếp — 207
    - 4.6.4 Cấu trúc bức điện — 207
    - 4.6.5 Mã hóa bit — 208
    - 4.6.6 Bảo toàn dữ liệu — 210
    - 4.6.7 Ghi chú và tài liệu tham khảo — 211
  - 4.7 Foundation Fieldbus — 212
    - 4.7.1 Kiến trúc giao thức — 212
    - 4.7.2 Cấu trúc mạng và kỹ thuật truyền dẫn — 213
    - 4.7.3 Cơ chế giao tiếp — 216
    - 4.7.4 Cấu trúc bức điện — 217
    - 4.7.5 Dịch vụ giao tiếp — 219
    - 4.7.6 Khối chức năng ứng dụng — 220
    - 4.7.7 Ghi chú và tài liệu tham khảo — 223
  - 4.8 Ethernet — 224
    - 4.8.1 Kiến trúc giao thức — 224
    - 4.8.2 Cấu trúc mạng và kỹ thuật truyền dẫn — 225
    - 4.8.3 Cơ chế giao tiếp — 227
    - 4.8.4 Cấu trúc bức điện — 228
    - 4.8.5 Truy nhập bus — 229
    - 4.8.6 Hiệu suất đường truyền và tính năng thời gian thực — 230
    - 4.8.7 Mạng LAN 802.3 chuyển mạch — 231
    - 4.8.8 Fast Ethernet — 232
    - 4.8.9 High Speed Ethernet — 234
    - 4.8.10 Industrial Ethernet — 236
    - 4.8.11 Ghi chú và tài liệu tham khảo — 236

<!-- PAGE pdf=11 book=NA -->
- Chương 5: Một số vấn đề trong tích hợp hệ thống — 238
  - 5.1 Thiết kế hệ thống mạng — 238
    - 5.1.1 Phân tích yêu cầu — 238
    - 5.1.2 Các bước tiến hành — 239
  - 5.2 Đánh giá và lựa chọn giải pháp mạng — 241
    - 5.2.1 Đặc thù của cấp ứng dụng — 241
    - 5.2.2 Đặc thù của lĩnh vực ứng dụng — 242
    - 5.2.3 Yêu cầu kỹ thuật chi tiết — 244
    - 5.2.4 Yêu cầu kinh tế — 245
  - 5.3 Một số chuẩn phần mềm tích hợp hệ thống — 246
    - 5.3.1 Chuẩn IEC 61131-5 — 246
    - 5.3.2 OPC (OLE for Process Control) — 249
  - 5.4 Ghi chú và tài liệu tham khảo — 253
- Danh mục thuật ngữ — 255

<!-- PAGE pdf=12 book=NA -->
# Danh mục hình vẽ

| Hình | Tên hình | Trang |
|---|---|---|
| *Hình 1.1:* | Nối dây truyền thống (a) và nối mạng công nghiệp (b) | 3 |
| *Hình 1.2:* | Mô hình phân cấp chức năng công ty sản xuất công nghiệp | 5 |
| *Hình 2.1:* | Vai trò của thông tin trong các hệ thống kỹ thuật | 11 |
| *Hình 2.2:* | Một số dạng tín hiệu thông dụng | 14 |
| *Hình 2.3:* | Nguyên tắc cơ bản của truyền thông | 16 |
| *Hình 2.4:* | Ví dụ mã hóa bít | 17 |
| *Hình 2.5:* | Truyền bit song song (a) và truyền bit nối tiếp (b) | 21 |
| *Hình 2.6:* | Nguyên tắc truyền bit nối tiếp | 22 |
| *Hình 2.7:* | Truyền simplex, half-duplex và duplex | 23 |
| *Hình 2.8:* | Các cấu trúc dạng bus | 28 |
| *Hình 2.9:* | Cấu trúc mạch vòng | 30 |
| *Hình 2.10:* | Xử lý sự cố trong mạch vòng đúp | 31 |
| *Hình 2.11:* | Sử dụng bộ chuyển mạch by-pass trong mạch vòng | 31 |
| *Hình 2.12:* | Cấu trúc hình sao | 32 |
| *Hình 2.13:* | Cấu trúc cây | 33 |
| *Hình 2.14:* | Dịch vụ có xác nhận và dịch vụ không xác nhận | 35 |
| *Hình 2.15:* | Xử lý giao thức theo mô hình lớp | 39 |
| *Hình 2.16:* | Mô hình qui chiếu ISO/OSI | 41 |
| *Hình 2.17:* | Ví dụ giao tiếp theo mô hình OSI | 47 |
| *Hình 2.18:* | So sánh TCP/IP với OSI | 49 |
| *Hình 2.19:* | Phân loại các phương pháp truy nhập bus | 56 |
| *Hình 2.20:* | Phương pháp chủ/tớ | 57 |
| *Hình 2.21:* | Cải thiện trao đổi dữ liệu giữa hai trạm tớ | 58 |
| *Hình 2.22:* | Phương pháp TDMA | 59 |
| *Hình 2.23:* | Hai dạng của phương pháp Token Passing | 60 |
| *Hình 2.24:* | Truy nhập bus kết hợp nhiều chủ (Multi-Master) | 62 |
| *Hình 2.25:* | Minh họa phương pháp CSMA/CD | 63 |
| *Hình 2.26:* | Minh họa phương pháp CSMA/CA | 65 |

<!-- PAGE pdf=13 book=NA -->
| Hình | Tên hình | Trang |
|---|---|---|
| *Hình 2.27:* | Mã hóa bit NRZ và RZ | 78 |
| *Hình 2.28:* | Mã hóa bit Manchester-II và AFP | 79 |
| *Hình 2.29:* | Mã hóa dịch tần số FSK | 80 |
| *Hình 2.30:* | Truyền dẫn không đối xứng (3 kênh, 4 dây dẫn) | 82 |
| *Hình 2.31:* | Truyền dẫn chênh lệch đối xứng (3 kênh, 7 dây dẫn) | 83 |
| *Hình 2.32:* | Điện áp chênh lệch đầu ra $V_{OD}$ và điện áp lệch $V_{OS}$ | 84 |
| *Hình 2.33:* | Điện áp chế độ chung $V_{CM}$ và chênh lệch điện áp đất $V_{GPD}$ | 84 |
| *Hình 2.34:* | Giao tiếp giữa hai máy tính thông qua Modem và RS-232 | 85 |
| *Hình 2.35:* | Qui định trạng thái logic của tín hiệu RS-232 | 86 |
| *Hình 2.36:* | Sơ đồ giắc cắm và chiều tín hiệu RS-232 loại DB-9 | 88 |
| *Hình 2.37:* | Sơ đồ giắc cắm RS-232 loại DB-25 | 89 |
| *Hình 2.38:* | Một số ví dụ ghép nối với RS-232 | 90 |
| *Hình 2.39:* | Sơ đồ bộ kích thích (driver) và bộ thu (receiver) RS-485 | 92 |
| *Hình 2.40:* | Qui định trạng thái logic của tín hiệu RS-485 | 93 |
| *Hình 2.41:* | Định nghĩa một tải đơn vị | 93 |
| *Hình 2.42:* | Quan hệ giữa tốc độ truyền và chiều dài dây dẫn tối đa trong RS-422/RS-485 sử dụng đôi dây xoắn AWG 24 | 94 |
| *Hình 2.43:* | Cấu hình mạng RS-485 hai dây | 95 |
| *Hình 2.44:* | Cấu hình mạng RS-485 sử dụng 4 dây | 96 |
| *Hình 2.45:* | Các phương pháp chặn đầu cuối RS-485/RS-422 | 97 |
| *Hình 3.1:* | Dải tần của các phương tiện truyền dẫn tiêu biểu | 103 |
| *Hình 3.2:* | Đôi dây xoắn và tác dụng trung hòa trường điện từ | 104 |
| *Hình 3.3:* | Hai kiểu cáp đôi dây xoắn - STP và UTP | 105 |
| *Hình 3.4:* | Cáp đôi dây xoắn STP (Siemens) | 106 |
| *Hình 3.5:* | Cấu tạo cáp đồng trục | 106 |
| *Hình 3.6:* | Suy giảm đường truyền của đôi dây xoắn và cáp đồng trục | 107 |
| *Hình 3.7:* | Nguyên tắc phản xạ toàn phần ($n_1 > n_2$) | 108 |
| *Hình 3.8:* | Nguyên tắc làm việc của cáp quang | 109 |
| *Hình 3.9:* | Ví dụ một sản phẩm cáp sợi thủy tinh | 110 |
| *Hình 3.10:* | Phạm vi chức năng của các thành phần giao diện mạng | 113 |
| *Hình 3.11:* | Cấu trúc tiêu biểu một bảng mạch giao diện bus | 114 |
| *Hình 3.12:* | Giao diện bus cho PLC với module truyền thông | 116 |
| *Hình 3.13:* | Ví dụ sơ đồ bề mặt các module giao diện mạng | 116 |
| *Hình 3.14:* | Sử dụng CPU tích hợp giao diện PROFIBUS-DP | 117 |

<!-- PAGE pdf=14 book=NA -->
| Hình | Tên hình | Trang |
|---|---|---|
| *Hình 3.15:* | Ví dụ cấu hình mạng PLC hỗn hợp | 117 |
| *Hình 3.16:* | Card giao diện PROFIBUS CP5412 Siemens) | 119 |
| *Hình 3.17:* | Ghép nối PC với bus trường qua cổng RS-232 | 120 |
| *Hình 3.18:* | Ghép nối vào/ra phân tán qua module giao diện DP | 121 |
| *Hình 3.19:* | Ghép nối thiết bị trường sử dụng DeviceNet module | 121 |
| *Hình 3.20:* | Ghép nối thiết bị trường tích hợp giao diện DeviceNet | 122 |
| *Hình 3.21:* | Kích cỡ bản vi mạch giao diện nối bus trường so với đồng 1 Euro (hình ảnh chụp sản phẩm của hãng Bürkert) | 122 |
| *Hình 3.22:* | Quan hệ giữa các phần mềm trong hệ thống mạng | 123 |
| *Hình 3.23:* | Repeater trong mô hình OSI | 127 |
| *Hình 3.24:* | Bridge trong mô hình OSI | 128 |
| *Hình 3.25:* | Router trong mô hình OSI | 129 |
| *Hình 3.26:* | Gateway trong mô hình OSI | 130 |
| *Hình 3.27:* | Một bộ nối PROFIBUS (Sub-D) | 131 |
| *Hình 3.28:* | Nguyên tắc làm việc của bộ chia và bộ chuyển mạch | 132 |
| *Hình 4.1:* | Kiến trúc giao thức của PROFIBUS | 135 |
| *Hình 4.2:* | Cấu hình Multi-Master trong PROFIBUS | 139 |
| *Hình 4.3:* | Các dịch vụ truyền dữ liệu PROFIBUS | 141 |
| *Hình 4.4:* | Ký tự khung UART sử dụng trong PROFIBUS | 143 |
| *Hình 4.5:* | Kiến trúc FMS trong mô hình OSI | 144 |
| *Hình 4.6:* | Các kiểu quan hệ giao tiếp PROFIBUS | 148 |
| *Hình 4.7:* | Nguyên tắc trao đổi dữ liệu tuần hoàn Master/Slave | 154 |
| *Hình 4.8:* | Giao tiếp trực tiếp giữa các trạm tớ | 156 |
| *Hình 4.9:* | Cấu hình ghép nối PROFIBUS-DP/PA | 158 |
| *Hình 4.10:* | Phạm vi định nghĩa của CAN trong mô hình OSI | 162 |
| *Hình 4.11:* | Cấu trúc khung dữ liệu ở CAN | 165 |
| *Hình 4.12:* | Cấu trúc khung lỗi ở CAN | 167 |
| *Hình 4.13:* | Cấu trúc khung quá tải ở CAN | 168 |
| *Hình 4.14:* | Mô hình đối tượng một trạm thiết bị DeviceNet | 176 |
| *Hình 4.15:* | Nguyên tắc định địa chỉ thuộc tính và dịch vụ DeviceNet | 177 |
| *Hình 4.16:* | Chu trình yêu cầu-đáp ứng Modbus | 184 |
| *Hình 4.17:* | Khung thông báo Modbus chế độ ASCII | 186 |
| *Hình 4.18:* | Khung thông báo Modbus chế độ RTU | 187 |
| *Hình 4.19:* | Khung thông báo Modbus trên Modbus Plus | 191 |

<!-- PAGE pdf=15 book=NA -->
| Hình | Tên hình | Trang |
|---|---|---|
| *Hình 4.20:* | Kiến trúc giao thức INTERBUS | 194 |
| *Hình 4.21:* | Cấu trúc mạng INTERBUS tiêu biểu | 195 |
| *Hình 4.22:* | Nguyên tắc làm việc của INTERBUS | 197 |
| *Hình 4.23:* | Giao thức truyền INTERBUS | 198 |
| *Hình 4.24:* | Cấu trúc khung giao thức INTERBUS (lớp 2) | 199 |
| *Hình 4.25:* | Cấu trúc bức điện INTERBUS (lớp 1) | 200 |
| *Hình 4.26:* | Ghép nối cảm biến và cơ cấu chấp hành số với AS-i | 204 |
| *Hình 4.27:* | Nguyên tắc ghép nối thiết bị trong một hệ AS-i | 205 |
| *Hình 4.28:* | Ví dụ cấu hình mạng AS-i | 206 |
| *Hình 4.29:* | Cấu trúc bức điện AS-i | 208 |
| *Hình 4.30:* | Cấu trúc các lệnh gọi từ trạm chủ AS-i | 208 |
| *Hình 4.31:* | Mã hóa đường truyền AS-i sử dụng phương pháp APM | 209 |
| *Hình 4.32:* | Kiến trúc giao thức Foundation Fieldbus | 213 |
| *Hình 4.33:* | Các cấu trúc mạng Foundation Fieldbus | 214 |
| *Hình 4.34:* | Các tín hiệu trong mạng Foundation Fieldbus | 215 |
| *Hình 4.35:* | Các cơ chế giao tiếp trong Foundation Fieldbus | 217 |
| *Hình 4.36:* | Cấu trúc bức điện trong Foundation Fieldbus | 218 |
| *Hình 4.37:* | Mã hóa các ô khởi đầu và ngăn cách trong bức điện Foundation Fieldbus | 218 |
| *Hình 4.38:* | Các thiết bị trường ảo tiêu biểu trong Foundation Fieldbus | 220 |
| *Hình 4.39:* | Ví dụ các khối chức năng trong một vòng kín điều khiển | 222 |
| *Hình 4.40:* | Mô tả các khối chức năng ứng dụng | 223 |
| *Hình 4.41:* | Ethernet/IEEE 802.3 trong tập chuẩn IEEE 802 | 224 |
| *Hình 4.42:* | Ba kiểu mạng Ethernet với cáp đồng trục và đôi dây xoắn | 226 |
| *Hình 4.43:* | Cấu trúc khung MAC theo IEEE 802.3/Ethernet | 228 |
| *Hình 4.44:* | Hiệu suất đường truyền Ethernet 10 Mbit/s | 231 |
| *Hình 4.45:* | Sử dụng bộ lặp trong mạng LAN 802.3 chuyển mạch | 232 |
| *Hình 4.46:* | Kiến trúc giao thức HSE | 235 |
| *Hình 4.47:* | Một cấu hình dự phòng HSE tiêu biểu | 236 |
| *Hình 5.1:* | Mô hình giao tiếp mạng theo IEC 61131 | 247 |
| *Hình 5.2:* | Kiến trúc sơ lược của OPC | 251 |
| *Hình 5.3:* | OPC Custom Interfaces | 252 |

<!-- PAGE pdf=16 book=NA -->
# Chương 1: Mở đầu

## 1.1 Mạng truyền thông công nghiệp là gì?

Sự phổ biến của các giải pháp tự động hóa sử dụng hệ thống truyền thông số là kết quả tổng hợp của các tiến bộ trong kỹ thuật vi điện tử, kỹ thuật máy tính, kỹ thuật thông tin và đương nhiên là của cả kỹ thuật tự động hóa. *Mạng truyền thông công nghiệp* hay *mạng công nghiệp* (MCN) là một khái niệm chung chỉ các *hệ thống mạng truyền thông số, truyền bit nối tiếp, được sử dụng để ghép nối các thiết bị công nghiệp*. Các hệ thống truyền thông công nghiệp phổ biến hiện nay cho phép liên kết mạng ở nhiều mức khác nhau, từ các cảm biến, cơ cấu chấp hành dưới cấp trường cho đến các máy tính điều khiển, thiết bị quan sát, máy tính điều khiển giám sát và các máy tính cấp điều hành xí nghiệp, quản lý công ty.

Để thấy rõ phạm vi đề cập của lĩnh vực truyền thông công nghiệp, ta cần phân biệt với các hệ thống mạng viễn thông và mạng máy tính. Về cơ sở kỹ thuật, mạng công nghiệp và các hệ thống *mạng viễn thông* có rất nhiều điểm tương đồng, tuy nhiên cũng có những điểm khác biệt sau:

- Mạng viễn thông có phạm vi địa lý và số lượng thành viên tham gia lớn hơn rất nhiều, nên các yêu cầu kỹ thuật (cấu trúc mạng, tốc độ truyền thông, tính năng thời gian thực,...) rất khác, cũng như các phương pháp truyền thông (truyền tải dải rộng/dải cơ sở, điều biến, dồn kênh, chuyển mạch,...) thường phức tạp hơn nhiều so với mạng công nghiệp.
- Đối tượng của mạng viễn thông bao gồm cả con người và thiết bị kỹ thuật, trong đó con người đóng vai trò chủ yếu. Vì vậy các dạng thông tin cần trao đổi bao gồm cả tiếng nói, hình ảnh, văn bản và dữ liệu. Đối tượng của mạng công nghiệp thuần túy là các thiết bị công nghiệp, nên dạng thông tin được quan tâm duy nhất là dữ liệu. Các kỹ thuật và công nghệ được dùng trong mạng viễn thông rất phong phú, trong khi kỹ thuật truyền dữ liệu theo chế độ bit nối tiếp là đặc trưng của mạng công nghiệp.

<!-- PAGE pdf=17 book=2 -->
Mạng truyền thông công nghiệp thực chất là một dạng đặc biệt của *mạng máy tính*, có thể so sánh với mạng máy tính thông thường ở những điểm giống nhau và khác nhau như sau:

- Kỹ thuật truyền thông số hay truyền dữ liệu là đặc trưng chung của cả hai lĩnh vực.
- Trong nhiều trường hợp, mạng máy tính sử dụng trong công nghiệp được coi là một phần (ở các cấp điều khiển giám sát, điều hành sản xuất và quản lý công ty) trong mô hình phân cấp của mạng công nghiệp.
- Yêu cầu về tính năng thời gian thực, độ tin cậy và khả năng tương thích trong môi trường công nghiệp của mạng truyền thông công nghiệp cao hơn so với một mạng máy tính thông thường, trong khi đó mạng máy tính thường đòi hỏi cao hơn về độ bảo mật.
- Mạng máy tính có phạm vi trải rộng rất khác nhau, ví dụ có thể nhỏ như mạng LAN cho một nhóm vài máy tính, hoặc rất lớn như mạng Internet. Trong nhiều trường hợp, mạng máy tính gián tiếp sử dụng dịch vụ truyền dữ liệu của mạng viễn thông. Trong khi đó, cho đến nay các hệ thống mạng công nghiệp thường có tính chất độc lập, phạm vi hoạt động tương đối hẹp.

Sự khác nhau trong phạm vi và mục đích sử dụng giữa các hệ thống mạng truyền thông công nghiệp với các hệ thống mạng viễn thông và mạng máy tính dẫn đến sự khác nhau trong các yêu cầu về mặt kỹ thuật cũng như kinh tế. Ví dụ, do yêu cầu kết nối nhiều nền máy tính khác nhau và cho nhiều phạm vi ứng dụng khác nhau, kiến trúc giao thức của các mạng máy tính phổ thông thường phức tạp hơn so với kiến trúc giao thức các mạng công nghiệp. Đối với các hệ thống truyền thông công nghiệp, đặc biệt là ở các cấp dưới thì các yêu cầu về tính năng thời gian thực, khả năng thực hiện đơn giản, giá thành hạ lại luôn được đặt ra hàng đầu.

## 1.2 Vai trò của mạng truyền thông công nghiệp

Ghép nối thiết bị, trao đổi thông tin là một trong những vấn đề cơ bản trong bất cứ một giải pháp tự động hóa nào. Một bộ điều khiển cần được ghép nối với các cảm biến và cơ cấu chấp hành. Giữa các bộ điều khiển trong một hệ thống điều khiển phân tán cũng cần trao đổi thông tin với nhau để phối hợp thực hiện điều khiển cả quá trình sản xuất. Ở một cấp cao hơn, các trạm vận hành trong trung tâm điều khiển cũng cần được

<!-- PAGE pdf=18 book=3 -->
ghép nối và giao tiếp với các bộ điều khiển để có thể theo dõi, giám sát toàn bộ quá trình sản xuất và hệ thống điều khiển.

> **[HÌNH VẼ - Hình 1.1: Nối dây truyền thống (a) và nối mạng công nghiệp (b)]**
> - **Loại hình:** Sơ đồ minh họa so sánh hai cách nối dây (hai hình con a và b).
> - **Các thành phần & nhãn chữ trong hình:** Nhãn "a)" bên trái và "b)" bên phải; mỗi hình gồm khoảng 10 thiết bị công nghiệp (vẽ dạng khối hộp nhỏ). Không có nhãn chữ nào khác trong hình.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** (a) Nối dây truyền thống (điểm-điểm): các thiết bị được nối trực tiếp với nhau bằng rất nhiều sợi dây chằng chịt, đan chéo, rối rắm. (b) Nối mạng công nghiệp: tất cả các thiết bị được nối vào một đường truyền chung duy nhất (bus) chạy vòng quanh dạng khung hình bình hành, mỗi thiết bị chỉ có một nhánh ngắn nối vào đường truyền; cấu trúc gọn gàng, đơn giản, tiết kiệm dây nối.

Vậy, mạng truyền thông công nghiệp có vai trò quan trọng như thế nào trong các lĩnh vực đo lường, điều khiển và tự động hóa ngày nay? Sử dụng mạng truyền thông công nghiệp, đặc biệt là bus trường để thay thế cách nối điểm-điểm cổ điển giữa các thiết bị công nghiệp (như được minh họa trên *Hình 1.1*) mang lại hàng loạt những lợi ích như sau:

- Đơn giản hóa cấu trúc liên kết giữa các thiết bị công nghiệp: Một số lượng lớn các thiết bị thuộc các chủng loại khác nhau được ghép nối với nhau thông qua một đường truyền duy nhất.
- Tiết kiệm dây nối và công thiết kế, lắp đặt hệ thống: Nhờ cấu trúc đơn giản, việc thiết kế hệ thống trở nên dễ dàng hơn nhiều. Một số lượng lớn cáp truyền được thay thế bằng một đường duy nhất, giảm chi phí đáng kể cho nguyên vật liệu và công lắp đặt.
- Nâng cao độ tin cậy và độ chính xác của thông tin: Khi dùng phương pháp truyền tín hiệu tương tự cổ điển, tác động của nhiễu dễ làm thay đổi nội dung thông tin mà các thiết bị không có cách nào nhận biết. Nhờ kỹ thuật truyền thông số, không những thông tin truyền đi khó bị sai lệch hơn, mà các thiết bị nối mạng còn có thêm khả năng tự phát hiện lỗi và chẩn đoán lỗi nếu có. Hơn thế nữa, việc bỏ qua nhiều lần chuyển đổi qua lại tương tự-số và số-tương tự nâng cao độ chính xác của thông tin.
- Nâng cao độ linh hoạt, tính năng mở của hệ thống: Một hệ thống mạng chuẩn hóa quốc tế tạo điều kiện cho việc sử dụng các thiết bị của nhiều hãng khác nhau. Việc thay thế thiết bị, nâng cấp và mở

<!-- PAGE pdf=19 book=4 -->
rộng phạm vi chức năng của hệ thống cũng dễ dàng hơn nhiều. Khả năng tương tác giữa các thành phần (phần cứng và phần mềm) được nâng cao nhờ các giao diện chuẩn.

- Đơn giản hóa/tiện lợi hóa việc tham số hóa, chẩn đoán, định vị lỗi, sự cố của các thiết bị : Với một đường truyền duy nhất, không những các thiết bị có thể trao đổi dữ liệu quá trình, mà còn có thể gửi cho nhau các dữ liệu tham số, dữ liệu trạng thái, dữ liệu cảnh báo và dữ liệu chẩn đoán. Các thiết bị có thể tích hợp khả năng tự chẩn đoán, các trạm trong mạng cũng có thể có khả năng cảnh giới lẫn nhau. Việc cấu hình hệ thống, lập trình, tham số hóa, chỉnh định thiết bị và đưa vào vận hành có thể thực hiện từ xa qua một trạm kỹ thuật trung tâm.
- Mở ra nhiều chức năng và khả năng ứng dụng mới của hệ thống: Sử dụng mạng truyền thông công nghiệp cho phép áp dụng các kiến trúc điều khiển mới như điều khiển phân tán, điều khiển phân tán với các thiết bị trường, điều khiển giám sát hoặc chẩn đoán lỗi từ xa qua Internet, tích hợp thông tin của hệ thống điều khiển và giám sát với thông tin điều hành sản xuất và quản lý công ty.

Có thể nói, mạng truyền thông công nghiệp đã làm thay đổi hẳn tư duy về thiết kế và tích hợp hệ thống. Ưu thế của giải pháp dùng mạng công nghiệp không những nằm ở phương diện kỹ thuật, mà còn ở khía cạnh hiệu quả kinh tế. Chính vì vậy, ứng dụng của nó rộng rãi trong hầu hết các lĩnh vực công nghiệp, như điều khiển quá trình, tự động hóa xí nghiệp, tự động hóa tòa nhà, điều khiển giao thông, v.v... Trong điều khiển quá trình, các hệ thống bus trường đã dần thay thế các mạch dòng tương tự (*current loop*) 4-20mA. Trong các hệ thống tự động hóa xí nghiệp hoặc tự động hóa tòa nhà, một số lượng lớn các phần tử trung gian được bỏ qua nhờ các hệ bus ghép nối trực tiếp các thiết bị cảm biến và chấp hành. Nói tóm lại, sử dụng mạng truyền thông công nghiệp là không thể thiếu được trong việc tích hợp các hệ thống tự động hóa hiện đại.

## 1.3 Phân loại và đặc trưng các hệ thống MCN

Để sắp xếp, phân loại và phân tích đặc trưng các hệ thống mạng truyền thông công nghiệp, ta dựa vào mô hình phân cấp quen thuộc cho các công ty, xí nghiệp sản xuất. Với loại mô hình này, các chức năng được phân thành nhiều cấp khác nhau, như được minh họa trên *Hình 1.2*.

<!-- PAGE pdf=20 book=5 -->
> **[HÌNH VẼ - Hình 1.2: Mô hình phân cấp chức năng công ty sản xuất công nghiệp]**
> - **Loại hình:** Sơ đồ phân cấp dạng kim tự tháp (mô hình phân cấp chức năng và các cấp mạng truyền thông tương ứng).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Cột bên trái (5 cấp chức năng, từ trên xuống): "Quản lý công ty", "Điều hành sản xuất", "Điều khiển giám sát", "Điều khiển", "Chấp hành".
>   - Cột bên phải (4 cấp mạng truyền thông, từ trên xuống): "Mạng công ty"; "Mạng xí nghiệp"; "Bus hệ thống / Bus quá trình / Bus điều khiển"; "Bus trường / Bus thiết bị / Bus cảm biến/chấp hành".
>   - Ở giữa: hình kim tự tháp chứa các thiết bị: đỉnh là một máy tính (cấp quản lý công ty); bên dưới hai máy tính (điều hành sản xuất); tiếp theo là các máy tính/trạm vận hành và một bộ điều khiển dạng rack (điều khiển giám sát); tiếp theo là các bộ điều khiển dạng PLC/rack và thiết bị (điều khiển); đáy là các module vào/ra, thiết bị trường, cảm biến/cơ cấu chấp hành (chấp hành).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Các thiết bị ở mỗi cấp được nối bằng một đường truyền ngang (bus) và nối lên cấp trên qua các đường thẳng đứng. Mạng công ty nằm giữa cấp Quản lý công ty và Điều hành sản xuất; Mạng xí nghiệp nằm giữa Điều hành sản xuất và Điều khiển giám sát; Bus hệ thống/Bus quá trình/Bus điều khiển nằm giữa Điều khiển giám sát và Điều khiển; Bus trường/Bus thiết bị/Bus cảm biến/chấp hành nằm giữa Điều khiển và Chấp hành. Kim tự tháp càng xuống dưới càng rộng (số lượng thiết bị càng nhiều). Năm cấp chức năng tương ứng với bốn cấp của hệ thống truyền thông.

Càng ở những cấp dưới thì các chức năng càng mang tính chất cơ bản hơn và đòi hỏi yêu cầu cao hơn về độ nhanh nhạy, thời gian phản ứng. Một chức năng ở cấp trên được thực hiện dựa trên các chức năng cấp dưới, tuy không đòi hỏi thời gian phản ứng nhanh như ở cấp dưới, nhưng ngược lại lượng thông tin cần trao đổi và xử lý lại lớn hơn nhiều. Có thể coi đây là một mô hình phân cấp chức năng cho cả hệ thống tự động hóa nói chung cũng như cho hệ thống truyền thông nói riêng của một công ty.

Tương ứng với năm cấp chức năng là bốn cấp của hệ thống truyền thông. Từ cấp điều khiển giám sát trở xuống thuật ngữ "bus" thường được dùng thay cho "mạng", với lý do phần lớn các hệ thống mạng phía dưới đều có cấu trúc vật lý hoặc logic kiểu bus (xem phần 2.5).

Như ta sẽ thấy, mô hình phân cấp chức năng sẽ tiện lợi cho việc thiết kế hệ thống và lựa chọn thiết bị. Trong thực tế ứng dụng, sự phân cấp chức năng có thể khác một chút so với trình bày ở đây, tùy thuộc vào mức độ tự động hoá và cấu trúc hệ thống cụ thể. Trong những trường hợp ứng dụng đơn giản như điều khiển trang thiết bị dân dụng (máy giặt, máy lạnh, điều hòa độ ẩm,...), sự phân chia nhiều cấp có thể hoàn toàn không cần thiết. Ngược lại, trong tự động hóa một nhà máy lớn hiện đại như điện nguyên tử, sản xuất xi măng, lọc dầu, ta có thể chia nhỏ hơn nữa các cấp chức năng để tiện theo dõi.

<!-- PAGE pdf=21 book=6 -->
#### Bus trường, bus thiết bị

*Bus trường* (*fieldbus*) thực ra là một khái niệm chung được dùng trong các ngành công nghiệp chế biến để chỉ các hệ thống bus nối tiếp, sử dụng kỹ thuật truyền tin số để kết nối các thiết bị thuộc cấp điều khiển (PC, PLC) với nhau và với các thiết bị ở cấp chấp hành, hay các thiết bị trường. Các chức năng chính của cấp chấp hành là đo lường, truyền động và chuyển đổi tín hiệu trong trường hợp cần thiết. Các thiết bị có khả năng nối mạng là các vào/ra phân tán (*distributed I/O*), các thiết bị đo lường (*sensor, transducer, transmitter*) hoặc cơ cấu chấp hành (*actuator, valve*) có tích hợp khả năng xử lý truyền thông. Một số kiểu bus trường chỉ thích hợp nối mạng các thiết bị cảm biến và cơ cấu chấp hành với các bộ điều khiển, cũng được gọi là *bus chấp hành/cảm biến*.

Trong công nghiệp chế tạo (tự động hóa dây chuyền sản xuất, gia công, lắp ráp) hoặc ở một số lĩnh vực ứng dụng khác như tự động hóa tòa nhà, sản xuất xe hơi, khái niệm *bus thiết bị* lại được sử dụng phổ biến. Có thể nói, bus thiết bị và bus trường có chức năng tương đương, nhưng do những đặc trưng riêng biệt của hai ngành công nghiệp, nên một số tính năng cũng khác nhau. Tuy nhiên, sự khác nhau này ngày càng trở nên không rõ rệt, khi mà phạm vi ứng dụng của cả hai loại đều được mở rộng và đan chéo sang nhau. Trong thực tế, người ta cũng dùng chung một khái niệm là bus trường.

Do nhiệm vụ của bus trường là chuyển dữ liệu quá trình lên cấp điều khiển để xử lý và chuyển quyết định điều khiển xuống các cơ cấu chấp hành, vì vậy yêu cầu về *tính năng thời gian thực* được đặt lên hàng đầu. Thời gian phản ứng tiêu biểu nằm trong phạm vi từ 0,1 tới vài miligiây. Trong khi đó, yêu cầu về lượng thông tin trong một bức điện thường chỉ hạn chế trong khoảng một vài byte, vì vậy tốc độ truyền thông thường chỉ cần ở phạm vi Mbit/s hoặc thấp hơn. Việc trao đổi thông tin về các biến quá trình chủ yếu mang tính chất định kỳ, tuần hoàn, bên cạnh các thông tin tham số hóa hoặc cảnh báo có tính chất bất thường.

Các hệ thống bus trường được sử dụng rộng rãi nhất hiện nay là PROFIBUS, ControlNet, INTERBUS, CAN, WorldFIP, P-NET, Modbus và gần đây phải kể tới Foundation Fieldbus. DeviceNet, AS-i, EIB và Bitbus là một vài hệ thống bus cảm biến/chấp hành tiêu biểu có thể nêu ra ở đây.

<!-- PAGE pdf=22 book=7 -->
#### Bus hệ thống, bus điều khiển

Các hệ thống mạng công nghiệp được dùng để kết nối các máy tính điều khiển và các máy tính trên cấp điều khiển giám sát với nhau được gọi là *bus hệ thống* (*system bus*) hay *bus quá trình* (*process bus*). Khái niệm sau thường chỉ được dùng trong lĩnh vực điều khiển quá trình. Qua bus hệ thống mà các máy tính điều khiển có thể phối hợp hoạt động, cung cấp dữ liệu quá trình cho các trạm kỹ thuật và trạm quan sát (có thể gián tiếp thông qua hệ thống quản lý cơ sở dữ liệu trên các trạm chủ) cũng như nhận mệnh lệnh, tham số điều khiển từ các trạm phía trên. Thông tin không những được trao đổi theo chiều dọc, mà còn theo chiều ngang. Các trạm kỹ thuật, trạm vận hành và các trạm chủ cũng trao đổi dữ liệu qua bus hệ thống¹. Ngoài ra các máy in báo cáo và lưu trữ dữ liệu cũng có thể được kết nối qua mạng này.

Chú ý sự phân biệt giữa các khái niệm bus trường và bus hệ thống không bắt buộc nằm ở sự khác nhau về kiểu bus được sử dụng, mà ở mục đích sử dụng - hay nói cách khác là ở các thiết bị được ghép nối. Trong một số giải pháp, một kiểu bus duy nhất được dùng cho cả ở hai cấp này.

Đối với bus hệ thống, tùy theo lĩnh vực ứng dụng mà đòi hỏi về tính năng thời gian thực có được đặt ra một cách ngặt nghèo hay không. Thời gian phản ứng tiêu biểu nằm trong khoảng một vài trăm miligiây, trong khi lưu lượng thông tin cần trao đổi lớn hơn nhiều so với bus trường. Tốc độ truyền thông tiêu biểu của bus hệ thống nằm trong phạm vi từ vài trăm kbit/s đến vài Mbit/s.

Khi bus hệ thống được sử dụng chỉ để ghép nối theo chiều ngang giữa các máy tính điều khiển, người ta thường dùng khái niệm *bus điều khiển*. Vai trò của bus điều khiển là phục vụ trao đổi dữ liệu thời gian thực giữa các trạm điều khiển trong một hệ thống có cấu trúc phân tán. Bus điều khiển thông thường có tốc độ truyền không cao, nhưng yêu cầu về tính năng thời gian thực thường rất khắt khe.

Do các yêu cầu về tốc độ truyền thông và khả năng kết nối dễ dàng nhiều loại máy tính, hầu hết các kiểu bus hệ thống thông dụng đều dựa trên nền Ethernet, ví dụ Industrial Ethernet, Fieldbus Foundation's High

---

¹ Trong một số giải pháp hệ thống, một mạng riêng - gọi là *terminal bus* - được sử dụng nối máy chủ với các trạm kỹ thuật và trạm vận hành. Tuy nhiên đây là một vấn đề thiết kế giải pháp, thực ra *terminal bus* không có đặc trưng gì khác so với bus hệ thống.

<!-- PAGE pdf=23 book=8 -->
Speed Ethernet (HSE), Ethernet/IP. Bên cạnh đó phải kể đến PROFIBUS-FMS, ControlNet và Modbus Plus.

#### Mạng xí nghiệp

Mạng xí nghiệp thực ra là một mạng LAN bình thường, có chức năng kết nối các máy tính văn phòng thuộc cấp điều hành sản xuất với cấp điều khiển giám sát. Thông tin được đưa lên trên bao gồm trạng thái làm việc của các quá trình kỹ thuật, các giàn máy cũng như của hệ thống điều khiển tự động, các số liệu tính toán, thống kê về diễn biến quá trình sản xuất và chất lượng sản phẩm. Thông tin theo chiều ngược lại là các thông số thiết kế, công thức điều khiển và mệnh lệnh điều hành. Ngoài ra, thông tin cũng được trao đổi mạnh theo chiều ngang giữa các máy tính thuộc cấp điều hành sản xuất, ví dụ hỗ trợ kiểu làm việc theo nhóm, cộng tác trong dự án, sử dụng chung các tài nguyên nối mạng (máy in, máy chủ,...).

Khác với các hệ thống bus cấp dưới, mạng xí nghiệp không yêu cầu nghiêm ngặt về tính năng thời gian thực. Việc trao đổi dữ liệu thường diễn ra không định kỳ, nhưng có khi với số lượng lớn tới hàng Mbyte. Hai loại mạng được dùng phổ biến cho mục đích này là Ethernet và Token-Ring, trên cơ sở các giao thức chuẩn như TCP/IP và IPX/SPX.

#### Mạng công ty

Mạng công ty nằm trên cùng trong mô hình phân cấp hệ thống truyền thông của một công ty sản xuất công nghiệp. Đặc trưng của mạng công ty gần với một mạng viễn thông hoặc một mạng máy tính diện rộng nhiều hơn trên các phương diện phạm vi và hình thức dịch vụ, phương pháp truyền thông và các yêu cầu về kỹ thuật. Chức năng của mạng công ty là kết nối các máy tính văn phòng của các xí nghiệp, cung cấp các dịch vụ trao đổi thông tin nội bộ và với các khách hàng như thư viện điện tử, thư điện tử, hội thảo từ xa qua điện thoại, hình ảnh, cung cấp dịch vụ truy cập Internet và thương mại điện tử, v.v... Hình thức tổ chức ghép nối mạng, cũng như các công nghệ được áp dụng rất đa dạng, tùy thuộc vào đầu tư của công ty. Trong nhiều trường hợp, mạng công ty và mạng xí nghiệp được thực hiện bằng một hệ thống mạng duy nhất về mặt vật lý, nhưng chia thành nhiều phạm vi và nhóm mạng làm việc riêng biệt.

Mạng công ty có vai trò như một đường cao tốc trong hệ thống hạ tầng cơ sở truyền thông của một công ty, vì vậy đòi hỏi về tốc độ truyền thông và độ an toàn, tin cậy đặc biệt cao. Fast Ethernet, FDDI, ATM là một vài ví dụ công nghệ tiên tiến được áp dụng ở đây trong hiện tại và tương lai.

<!-- PAGE pdf=24 book=9 -->
## 1.4 Về nội dung cuốn sách

Cuốn sánh đề cập tới hai mảng nội dung chính là cơ sở kỹ thuật truyền thông công nghiệp và thiết kế hệ thống với các hệ thống mạng công nghiệp tiêu biểu. Mặc dù trọng tâm ứng dụng nằm ở các lĩnh vực điều khiển quá trình và tự động hóa xí nghiệp, một số hệ thống thông dụng đối với các phạm vi ứng dụng khác cũng được giới thiệu.

Chương 2 tiếp theo trình bày những vấn đề cơ sở trong kỹ thuật truyền thông nói chung và phân tích những yêu cầu đặc trưng về khả năng ứng dụng trong tự động hóa công nghiệp nói riêng. Phần này mang nặng tính chất lý thuyết cơ sở, đưa ra và củng cố các khái niệm, thuật ngữ, giới thiệu các mô hình truyền thông, phương pháp kiểm soát truy nhập đường truyền, mã hóa bit, biện pháp bảo toàn dữ liệu, phương tiện truyền thông và kỹ thuật truyền dẫn tín hiệu.

Các thành phần của một hệ thống mạng được mô tả trong chương 3. Bên cạnh các phương tiện truyền thông và thành phần giao diện mạng, chương này cũng giới thiệu một số thiết bị liên kết và linh kiện mạng tiêu biểu khác.

Chương 4 giới thiệu một số hệ thống mạng công nghiệp tiêu biểu, trong đó có các hệ thống bus trường theo chuẩn quốc tế IEC 61158 như PROFIBUS, INTERBUS và Foundation Fieldbus, cũng như các hệ thống bus thông dụng khác như AS-i, CAN, DeviceNet và Modbus. Đặc biệt, phần 4.8 đi sâu về Ethernet và giới thiệu sơ qua các hệ thống dựa trên cơ sở của Ethernet. Các ưu điểm và nhược điểm về tính năng kỹ thuật cũng như lĩnh vực ứng dụng tiêu biểu được bàn chi tiết.

Chương 5 bàn về một vài vấn đề tiêu biểu trong xây dựng một hệ thống mạng truyền thông công nghiệp, trong đó có việc lựa chọn một giải pháp mạng thích hợp. Một số chuẩn giao tiếp có vai trò quan trọng trong bài toán tích hợp hệ thống trên cơ sở mạng truyền thông công nghiệp cũng được giới thiệu trong chương này.

## 1.5 Ghi chú và tài liệu tham khảo

"Mạng công nghiệp" là một đề tài thu hút nhiều sự quan tâm của người sử dụng trong công nghiệp. Tuy nhiên, khái niệm này đôi khi cũng bị lạm dụng để chỉ cả một hệ thống điều khiển và giám sát phân tán, một nghĩa cách xa với bản chất thực của nó chỉ là hệ thống truyền thông, hay nói

<!-- PAGE pdf=25 book=10 -->
cách khác chỉ là hạ tầng cơ sở cho việc giao tiếp giữa các thiết bị công nghiệp. Cuốn sách trên tay bạn đọc chỉ đề cập tới các vấn đề của truyền thông công nghiệp.

Để tiện theo dõi, sau mỗi chương và mục lớn đều có phần chú thích và hướng dẫn đọc tham khảo tài liệu. Chi tiết về các tài liệu tham khảo về mỗi đề tài cũng được liệt kê ở cuối mỗi chương mục.

Tổng quan về các hệ thống bus dùng trong tự động hóa được trình bày khá đầy đủ trong [1] hoặc [2]. Một nguồn tài liệu thuận tiện là các trang trên Internet. Phần lớn các hệ thống mạng công nghiệp đều có các trang Web riêng, như được liệt kê ở cuối mỗi chương mục tương ứng. Các nhà sản xuất thiết bị cũng thường cung cấp các tài liệu kỹ thuật liên quan tới hệ thống bus mình hỗ trợ, tuy thuật ngữ sử dụng khó có sự thống nhất và tính thông tin ở mỗi tài liệu cũng rất khác nhau.

Khái niệm bus trường được định nghĩa, giải thích trong nhiều tài liệu, tuy nhiên không cố sự thống nhất. Cũng như vậy, mô hình phân cấp chức năng được đề cập nhiều, song cách phân cấp và gọi tên các cấp tương đối đa dạng, bạn đọc có thể tham khảo [3], [4] và [5].

#### Tài liệu tham khảo

- [1] Werner Kriesel, T. Heimbold, D. Telschow: *Bustechnologien für die Automation*. Hüthig, Heidelberg, 2000.
- [2] Gerhard Schnell: *Bussysteme in der Automatisierungstechnik*. Vieweg, Braunschweig/Wiesbaden, 1999.
- [3] Rudolf Lauber, Peter Göhner: *Prozessautomatisierung 1*. Springer, 1999.
- [4] Hoàng M. Sơn: "Điều khiển phân tán", *Tự động hóa ngày nay*, số 2, 1999.
- [5] Béla G. Lipták (Chủ biên): *Instrument Engineer's Handbook - Process Control*. 3nd Edition. Chilton Book Company. 1997.

<!-- PAGE pdf=26 book=NA -->
# Chương 2: Cơ sở kỹ thuật

## 2.1 Các khái niệm cơ bản

Trong phần này, một số khái niệm cơ bản và thuật ngữ thông dụng trong kỹ thuật truyền thông công nghiệp sẽ được giới thiệu và củng cố.

### 2.1.1 Thông tin, dữ liệu và tín hiệu

#### Thông tin

*Thông tin* là một trong những khái niệm cơ sở quan trọng nhất trong khoa học kỹ thuật, cũng giống như vật chất và năng lượng. Các đầu vào cũng như các đầu ra của một hệ thống kỹ thuật chỉ có thể là vật chất, năng lượng hoặc thông tin, như mô tả trên *Hình 2.1*. Một hệ thống xử lý thông tin hoặc một hệ thống truyền thông là một hệ thống kỹ thuật chỉ quan tâm tới các đầu vào và đầu ra là thông tin. Tuy nhiên, đa số các hệ thống kỹ thuật khác thường có các đầu vào và đầu ra hỗn hợp (vật chất, năng lượng và thông tin).

> **[HÌNH VẼ - Hình 2.1: Vai trò của thông tin trong các hệ thống kỹ thuật]**
> - **Loại hình:** Sơ đồ khối.
> - **Các thành phần & nhãn chữ trong hình:** Khối chữ nhật ở giữa ghi "HỆ THỐNG KỸ THUẬT"; bên trái (đầu vào) ghi "vật chất", "năng lượng", "thông tin"; bên phải (đầu ra) ghi "vật chất", "năng lượng", "thông tin".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Một mũi tên lớn từ trái đi vào khối "HỆ THỐNG KỸ THUẬT" (đầu vào: vật chất, năng lượng, thông tin) và một mũi tên lớn từ khối đi ra bên phải (đầu ra: vật chất, năng lượng, thông tin). Ý nghĩa: đầu vào và đầu ra của một hệ thống kỹ thuật chỉ có thể là vật chất, năng lượng hoặc thông tin.

Thông tin là thước đo mức nhận thức, sự hiểu biết về một vấn đề, một sự kiện hoặc một hệ thống. Ví dụ, một thông tin cho chúng ta biết một cách chính xác hay tương đối về nhiệt độ ngoài trời hay mực nước trong bể chứa. Thông tin giúp chúng ta phân biệt giữa các mặt của một vấn đề, giữa các trạng thái của một sự vật. Nói một cách khác, *thông tin chính là sự loại trừ tính bất định*. Trong khi vật chất và năng lượng là nền tảng của vật lý và hoá học, thì thông tin chính là chủ thể của tin học và công nghệ thông tin.

<!-- PAGE pdf=27 book=12 -->
Thông tin là cơ sở cho sự giao tiếp. Thông qua việc giao tiếp mà các đối tác có thêm hiểu biết lẫn nhau hoặc về cùng một vấn đề, một sự kiện hoặc một hệ thống.

#### Dữ liệu

Thông tin là một đại lượng khá trừu tượng, vì vậy cần được biểu diễn dưới một hình thức khác. Khả năng biểu diễn thông tin rất đa dạng, ví dụ qua chữ viết, hình ảnh, cử chỉ, v.v... Dạng biểu diễn thông tin phụ thuộc vào mục đích, tính chất của ứng dụng. Đặc biệt, thông tin có thể được mô tả, hay nói cách khác là được "số lượng hoá" bằng *dữ liệu* để có thể lưu trữ và xử lý trong máy tính. Trong trường hợp đó, ta cũng nói rằng thông tin được *số hoá* sử dụng hệ đếm nhị phân, hay *mã hóa nhị phân*. Nói trong ngữ cảnh cấu trúc một bức điện, dữ liệu chính là phần thông tin hữu ích được biểu diễn bằng dãy các bit {1,0}.

Tuy trong thực tế, các khái niệm như xử lý thông tin và xử lý dữ liệu, truyền tải thông tin và truyền tải dữ liệu hay được dùng với các ý nghĩa tương tự, ta cần phân biệt rõ ràng giữa thông tin và dữ liệu. Ví dụ, hai tập dữ liệu khác nhau có thể mô tả cùng một nội dung thông tin. Ngược lại, hai tập dữ liệu giống nhau có thể mang những thông tin khác nhau, tùy theo cách mô tả. Ta có thể so sánh quan hệ giữa dữ liệu và thông tin với quan hệ trong toán học giữa số và ý nghĩa sử dụng của số.

Theo nghĩa thứ hai, dữ liệu được hiểu là phần biểu diễn thông tin hữu dụng (thông tin nguồn) trong một bức điện. Tuy nhiên, căn cứ vào ngữ cảnh cụ thể mà ta không sợ nhầm lẫn giữa hai cách sử dụng thuật ngữ này.

#### Lượng thông tin

Thông tin chính là sự xoá bỏ tính bất định, ví dụ một sự khẳng định về một sự kiện có xảy ra hay không, một câu trả lời đúng hay sai. Mức độ của sự xóa bỏ tính bất định này - hay nói cách khác, giá trị về sự hiểu biết một nguồn thông tin mang lại - được gọi là *lượng thông tin*. Chính vì dữ liệu là một dạng biểu diễn thông tin có thể xử lý được trong máy tính, nên lượng thông tin được cũng được đo bằng đơn vị dữ liệu (*bit* = ***b**inary dig**it***). Trong trường hợp thông tin về sự khẳng định đúng/sai, rõ ràng chỉ cần một bit để ghi mã 1 hoặc 0, hay nói cách khác là lượng thông tin bằng 1 bit. Với một ví dụ khác, để biểu diễn hay phân biệt một màu nào trong số 16 màu ta cần 4 bit, trong 256 màu cần 8 bit. Để biểu diễn hay phân biệt

<!-- PAGE pdf=28 book=13 -->
một chữ cái trong bảng ký tự có 256 chữ cái và ký hiệu cần 8 bit. Một thông báo cần gửi đi như "Hello" gồm có 5 ký tự sẽ cần 40 bit. Ta nói rằng, lượng thông tin ở đây là 4 bit, 8 bit, 40 bit.... Ta có 1 kbit = 1024 bit, 1 Mbit = 1024 kbit và 1 Gbit = 1024 Mbit.

#### Tín hiệu

Việc trao đổi thông tin (giữa người và người, giữa người và máy) hay dữ liệu (giữa máy và máy) chỉ có thể thực hiện được nhờ *tín hiệu*. Có thể định nghĩa, tín hiệu là diễn biến của một đại lượng vật lý chứa đựng tham số thông tin/dữ liệu và có thể truyền dẫn được. Theo quan điểm toán học thì tín hiệu được coi là một hàm của thời gian. Trong các lĩnh vực kỹ thuật, các loại tín hiệu thường dùng là điện, quang, khí nén, thủy lực và âm thanh.

Các tham số sau đây thường được dùng trực tiếp, gián tiếp hay kết hợp để biểu thị nội dung thông tin:

- Biên độ (điện áp, dòng,...)
- Tần số, nhịp xung, độ rộng của xung, sườn xung
- Pha, vị trí xung

Không phân biệt tính chất vật lý của tín hiệu (điện, quang, khí nén,...), ta có thể phân loại tín hiệu dựa theo tập hợp giá trị của tham số thông tin hoặc dựa theo diễn biến thời gian thành những dạng sau:

- *Tương tự*: Tham số thông tin có thể có một giá trị bất kỳ trong một khoảng nào đó
- *Rời rạc*: Tham số thông tin chỉ có thể có một số giá trị (rời rạc) nhất định.
- *Liên tục*: Tín hiệu có ý nghĩa tại bất kỳ thời điểm nào trong một khoảng thời gian quan tâm. Nói theo ngôn ngữ toán học, một tín hiệu liên tục là một hàm liên tục của biến thời gian trong một khoảng xác định.
- *Gián đoạn*: Tín hiệu chỉ có ý nghĩa tại những thời điểm nhất định.

Thực ra, các đường biểu diễn tín hiệu trên *Hình 2.2b, c* và *d* chỉ có tính chất minh họa, các tín hiệu thực thường không có dạng lý tưởng như vậy, mà biên độ, pha hay tần số của chúng nằm trong những khoảng giá trị liên tục.

<!-- PAGE pdf=29 book=14 -->
Việc sử dụng các dạng tín hiệu khác nhau cũng là để thể hiện thông tin phục vụ những mục đích sử dụng khác nhau. Khi các giá trị tham số thông tin của một tín hiệu được biểu diễn bằng mã nhị phân, thì dạng tín hiệu đặc biệt này được gọi là *tín hiệu số*. Nói một cách khác, tín hiệu số dùng để truyền tải thông tin đã được mã hóa nhị phân. Với tín hiệu số, ta chỉ cần phân biệt giữa hai trạng thái của tín hiệu ứng với các bit 0 và 1, vì vậy sẽ hạn chế được một cách hiệu quả sự sai lệch thông tin bởi sự tác động của nhiễu.

> **[HÌNH VẼ - Hình 2.2: Một số dạng tín hiệu thông dụng]**
> - **Loại hình:** Giản đồ tín hiệu (4 đồ thị con a, b, c, d; trục tung y, trục hoành thời gian t).
> - **Các thành phần & nhãn chữ trong hình:**
>   - a) Đường cong hình sin liên tục (dao động lên trên rồi xuống dưới trục t). Chú thích: "Dạng tín hiệu: tương tự, liên tục"; "Tham số thông tin: Biên độ".
>   - b) Dãy xung hẹp cách đều nhau theo thời gian, mỗi xung có chiều cao (biên độ) khác nhau, theo đường bao hình sin (các xung dương cao dần rồi thấp dần, sau đó các xung âm dưới trục t). Chú thích: "Dạng tín hiệu: tương tự, gián đoạn"; "Tham số thông tin: Biên độ xung".
>   - c) Tín hiệu dạng bậc thang, chỉ nhận một số mức biên độ rời rạc nhất định (các mức được đánh dấu bằng đường nét đứt nằm ngang), thay đổi liên tục theo thời gian (tăng dần lên mức cao rồi giảm dần). Chú thích: "Dạng tín hiệu: rời rạc, liên tục"; "Tham số thông tin: Biên độ".
>   - d) Dãy xung chữ nhật có cùng biên độ, xuất hiện tại các thời điểm nhất định (các vạch nét đứt thẳng đứng đánh dấu các khe thời gian); mật độ/tần số xung thay đổi. Chú thích: "Dạng tín hiệu: rời rạc (số), gián đoạn"; "Tham số thông tin: Tần số xung".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Bố cục 2×2: a) trên-trái, b) trên-phải, c) dưới-trái, d) dưới-phải. Minh họa cách phân loại tín hiệu theo tập giá trị tham số thông tin (tương tự/rời rạc) và theo diễn biến thời gian (liên tục/gián đoạn).

Lưu ý sự phân biệt giữa tín hiệu tương tự với tín hiệu rời rạc không đơn thuần ở dạng tín hiệu thực tế được dùng, mà quan trọng hơn là ở ý nghĩa của tham số thông tin sử dụng trong tín hiệu. Tham số thông tin không nhất thiết phải là một biến số học, mà rất có thể một biến logic. Như vậy, nhìn vào một tín hiệu ta chưa thể nói ngay được đó là tín hiệu số hay không. Ví dụ, ta hoàn toàn có thể sử dụng một tín hiệu như trên *Hình 2.2a* để mã hóa các bít 1 và 0 ứng với biên độ lớn hoặc nhỏ hơn không. Trong trường hợp này, tham số thông tin không phải là giá trị số học của biên độ, mà là giá trị logic của mệnh đề "biên độ lớn hơn 0?".

<!-- PAGE pdf=30 book=15 -->
### 2.1.2 Truyền thông, truyền dữ liệu và truyền tín hiệu

#### Giao tiếp và truyền thông

Giao tiếp hay truyền thông là một quá trình trao đổi thông tin giữa hai chủ thể với nhau, được gọi là các đối tác giao tiếp, theo một phương pháp được qui định trước. Đối tác này có thể điều khiển đối tác kia, hoặc quan sát trạng thái của đối tác. Các đối tác giao tiếp có thể là người hoặc hệ thống kỹ thuật - tức là các thiết bị phần cứng (đối tác vật lý) hoặc các chương trình phần mềm (đối tác logic). Trong trường hợp sau, khái niệm truyền thông thường được sử dụng thay cho khái niệm giao tiếp. Tuy nhiên, khái niệm giao tiếp có ý nghĩa bao trùm hơn. Trong phạm vi cuốn sách này chỉ đề cập tới hệ thống truyền thông công nghiệp, ở đây các đối tác truyền thông thuần túy là các thiết bị, hệ thống kỹ thuật, nên hai thuật ngữ giao tiếp và truyền thông được sử dụng với nghĩa tương đương.

Để thực hiện việc giao tiếp hay truyền thông ta cần các tín hiệu thích hợp, có thể là tín hiệu tương tự hay tín hiệu số. Sự phân biệt giữa tín hiệu và thông tin dẫn tới sự phân biệt giữa xử lý tín hiệu và xử lý thông tin, giữa truyền tín hiệu với truyền thông. Có thể sử dụng các dạng tín hiệu rất khác nhau để truyền tải một nguồn thông tin, cũng như một tín hiệu có thể mang nhiều nguồn thông tin khác nhau.

Trên cơ sở các dạng tín hiệu khác nhau, người ta có thể phân biệt các kiểu giao tiếp như:

- Giao tiếp tiếng nói
- Giao tiếp hình ảnh
- Giao tiếp văn bản
- Giao tiếp dữ liệu

Chính vì dữ liệu là một dạng biểu diễn thông tin sử dụng mã nhị phân, truyền tải thông tin sử dụng tín hiệu số cũng được gọi là truyền dữ liệu. Có thể nói, truyền dữ liệu là phương pháp truyền thông duy nhất giữa các máy tính, tức trong mạng máy tính. Ngày nay, kỹ thuật số cũng được ứng dụng rộng rãi trong việc truyền tải tiếng nói, hình ảnh và văn bản, vì vậy truyền dữ liệu đóng vai trò quan trọng hàng đầu.

Như trên đã đề cập, sự phân biệt giữa tín hiệu số và tín hiệu tương tự phụ thuộc vào ý nghĩa của tham số thông tin mà tín hiệu đó mang. Sự phân biệt giữa phương pháp truyền tín hiệu sử dụng kỹ thuật số (gọi tắt là

<!-- PAGE pdf=31 book=16 -->
truyền tín hiệu số) với các phương pháp truyền tín hiệu truyền thống cũng tương tự như vậy. Trong các hệ thống truyền thông công nghiệp hiện đại ta chỉ quan tâm tới truyền tín hiệu số, hay nói cách khác là truyền dữ liệu. Các chuẩn giao tiếp trong các hệ thống này cũng là các chuẩn giao tiếp số.

#### Mã hóa/Giải mã

*Hình 2.3* minh họa nguyên tắc cơ bản của truyền thông. Thông tin cần trao đổi giữa các đối tác được mã hóa trước khi được một hệ thống truyền dẫn tín hiệu chuyển tới phía bên kia. Trong thuật ngữ truyền thông, mã hóa chỉ quá trình biến đổi nguồn thông tin (dữ liệu) cần trao đổi sang một chuỗi tín hiệu thích hợp để truyền dẫn. Quá trình này ít nhất thường bao gồm hai bước: *mã hóa nguồn* và *mã hóa đường truyền*.

Trong quá trình mã hóa nguồn, dữ liệu mang thông tin thực dụng hay dữ liệu nguồn được bổ sung các thông tin phụ trợ cần thiết cho việc truyền dẫn, ví dụ địa chỉ bên gửi và bên nhận, kiểu dữ liệu, thông tin kiểm lỗi, v.v... Dữ liệu trước khi gửi đi cũng có thể được phân chia thành nhiều gói dữ liệu bức điện để phù hợp với phương pháp truyền, nén lại để tăng hiệu suất đường truyền, hoặc mã hóa bảo mật. Như vậy, lượng thông tin chứa đựng trong một tín hiệu sẽ nhiều hơn lượng thông tin thực dụng cần truyền tải.

> **[HÌNH VẼ - Hình 2.3: Nguyên tắc cơ bản của truyền thông]**
> - **Loại hình:** Sơ đồ khối
> - **Các thành phần & nhãn chữ trong hình:** Hai khối "Đối tác truyền thông" (bên trái và bên phải, ở trên); hai khối "Mã hóa/Giải mã" (bên trái và bên phải, ở dưới); một khối ở giữa "Hệ thống truyền dẫn tín hiệu".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Mỗi "Đối tác truyền thông" nối với khối "Mã hóa/Giải mã" của nó bằng mũi tên hai chiều (thẳng đứng). Mỗi khối "Mã hóa/Giải mã" nối với khối "Hệ thống truyền dẫn tín hiệu" ở giữa bằng mũi tên hai chiều (nằm ngang). Thứ tự từ trái sang phải: Đối tác truyền thông ↔ Mã hóa/Giải mã ↔ Hệ thống truyền dẫn tín hiệu ↔ Mã hóa/Giải mã ↔ Đối tác truyền thông. Ý nghĩa: thông tin được mã hóa trước khi hệ thống truyền dẫn chuyển tới phía bên kia, rồi được giải mã ở phía nhận; truyền thông diễn ra theo cả hai chiều.

Sau khi đã được mã hóa nguồn, *mã hóa đường truyền* là quá trình tạo tín hiệu tương ứng với các bit trong gói dữ liệu hay bức điện theo một phương pháp nhất định để phù hợp với đường truyền và kỹ thuật truyền. *Hình 2.4* minh họa một ví dụ mã hóa đường truyền đơn giản, các bit 0 được thể hiện bằng mức điện áp cao và các bit 1 bằng mức điện áp thấp.

Trong truyền thông công nghiệp, mã hóa đường truyền đồng nghĩa với *mã hóa bit*, bởi tín hiệu do khâu mã hóa từng bit tạo ra cũng chính là tín hiệu được truyền dẫn. Đối với các hệ thống truyền thông khác, quá trình

<!-- PAGE pdf=32 book=17 -->
mã hóa đường truyền có thể bao hàm việc điều biến tín hiệu và dồn kênh, cho phép truyền cùng một lúc nhiều nguồn thông tin và truyền tốc độ cao. Việc dồn kênh có thể thực hiện theo phương pháp phân chia tần số, phân chia thời gian hoặc phân chia mã.

> **[HÌNH VẼ - Hình 2.4: Ví dụ mã hóa bít]**
> - **Loại hình:** Giản đồ xung-tín hiệu
> - **Các thành phần & nhãn chữ trong hình:** Dãy bit ghi phía trên: 0 1 1 0 1 0 0 1 (8 bit). Bên dưới là dạng tín hiệu xung vuông hai mức điện áp (mức cao/mức thấp), trục thời gian được chia thành 8 ô nhịp đều nhau bằng các vạch đứng, mỗi ô ứng với một bit.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Mỗi nhịp đều đặn ứng với một bit; mức tín hiệu giữ không đổi trong suốt một nhịp bit và chỉ thay đổi ở ranh giới nhịp khi giá trị bit thay đổi. Trong hình vẽ, các bit 0 ứng với mức thấp và các bit 1 ứng với mức cao (dạng sóng: thấp – cao – cao – thấp – cao – thấp – thấp – cao). (Lưu ý: đoạn văn trước đó trong sách mô tả bit 0 là mức điện áp cao và bit 1 là mức điện áp thấp.) Hình minh họa mã hóa đường truyền đơn giản và việc phát tín hiệu theo nhịp đều đặn để đồng bộ hóa.

Trong một tín hiệu được truyền tải đi, cần có một phương pháp để bên nhận phân biệt giới hạn giữa các bit dữ liệu nối tiếp nhau, gọi là phương pháp *đồng bộ hóa*. Để tạo điều kiện thực hiện được việc này một cách đơn giản, tín hiệu thường được phát theo nhịp đều đặn, mỗi nhịp ứng với một bit, như được minh họa trên *Hình 2.4*.

Quá trình ngược lại với mã hóa là *giải mã*, tức là chuyển đổi các tín hiệu nhận được thành dãy bit tương ứng và sau đó xử lý, loại bỏ các thông tin bổ sung để tái tạo thông tin nguồn.

#### Điều chế và điều biến tín hiệu

*Điều chế* và *điều biến* là hai khái niệm được dùng với nghĩa rất gần nhau. Điều chế được hiểu là quá trình tạo một tín hiệu trực tiếp mang tham số thông tin, thể hiện qua biên độ, tần số hoặc pha, trong đó tham số thông tin có thể lấy một giá trị bất kỳ. Một trường hợp đặc biệt của điều chế là khi nó được sử dụng vào mục đích truyền dữ liệu và tham số thông tin chỉ có thể lấy hai giá trị logic 1 và 0, người ta dùng khái niệm mã hóa bit như giới thiệu ở trên. Điều chế còn tìm thấy ứng dụng trong các bộ chuyển đổi D/A, các bộ tạo xung (điều chế độ rộng xung, điều chế tần số xung, điều chế vị trí xung, điều chế mã xung).

Khác một chút, điều biến chỉ quá trình dùng tín hiệu mang thông tin để điều khiển, biến đổi các tham số thích hợp của một tín hiệu thứ hai (*tín hiệu mang*). Mục đích cơ bản của điều biến là sử dụng một tín hiệu mang có một dải tần khác để thực hiện phương pháp dồn kênh phân chia tần số, hoặc để tránh truyền dẫn ở dải tần cơ sở dễ bị nhiễu. Đôi khi ranh giới để phân biệt giữa điều chế và điều biến cũng không hoàn toàn rõ ràng, vì vậy trong thực tế khái niệm thứ nhất thường được dùng chung cho cả hai trường hợp. Trong tiếng Anh người ta cũng dùng một thuật ngữ chung là

<!-- PAGE pdf=33 book=18 -->
*modulation*, tuy nhiên tùy theo ngữ cảnh mà được hiểu theo hai nghĩa khác nhau.

#### Tốc độ truyền và tốc độ bit

Thời gian cần để truyền một tập dữ liệu, ví dụ một ký tự, phụ thuộc vào hai yếu tố là *tốc độ baud* và phương pháp mã hóa bit. Tốc độ baud được định nghĩa là số lần tín hiệu thay đổi giá trị tham số thông tin (ví dụ biên độ) trong một giây và có đơn vị là *Baud*. Do hầu hết các hệ thống truyền dữ liệu hoạt động theo nhịp tuần hoàn, tốc độ baud tương đương với *tần số nhịp* của hệ thống thu phát. Cũng cần lưu ý rằng, đối với nhiều phương pháp mã hóa bit, tín hiệu không bắt buộc phải thay đổi trạng thái trong mỗi nhịp, vì thế khái niệm tốc độ baud không hoàn toàn chính xác. Thay vào đó, người ta sử dụng các khái niệm tốc độ truyền hay tốc độ bit.

*Tốc độ truyền* hay *tốc độ bit* được tính bằng số bit dữ liệu được truyền đi trong một giây, tính bằng *bit/s* hoặc *bps* (***b**it **p**er **s**econd*). Nếu tần số nhịp được ký hiệu là f và số bit truyền đi trong một nhịp là n, số bit được truyền đi trong một giây sẽ là $v = f*n$. Như vậy, có hai cách để tăng tốc độ truyền tải là tăng tần số nhịp hoặc tăng số bit truyền đi trong một nhịp. Nếu mỗi nhịp chỉ có một bit duy nhất được chuyển đi thì $v = f$. Như vậy, chỉ đối với các phương pháp mã hóa bit sử dụng hai trạng tín hiệu, và trạng thái tín hiệu thay đổi luân phiên sau mỗi nhịp thì tốc độ bit mới tương đương với tốc độ baud, hay 1Baud tương đương với 1bit/s.

Cần phân biệt giữa tốc độ truyền thông tin hữu ích và tốc độ truyền thông tin tổng thể. Một thông tin cần truyền đi (thông tin hữu ích) sẽ mã hóa nguồn, tức được đóng gói và bổ sung các thông tin phụ trợ cần thiết cho việc truyền tải (*overhead*). Vì vậy tốc độ truyền thông tin tổng thể có thể lớn hơn rất nhiều so với tốc độ truyền thông tin hữu ích, phụ thuộc vào hệ thống truyền thông. Thực tế, tốc độ truyền thông tin hữu ích rất khó xác định được một cách chính xác.

#### Thời gian bit/Chu kỳ bit

Trong việc phân tích, đánh giá tính năng thời gian của một hệ thống truyền thông thì thời gian bit là một giá trị hay được dùng. *Thời gian bit* hay *chu kỳ bit* được định nghĩa là thời gian trung bình cần thiết để chuyển một bit, hay chính bằng giá trị nghịch đảo của tốc độ truyền tải:

$$T_B = 1/v$$

$$T_B = 1/f, \text{ trường hợp } n = 1$$

<!-- PAGE pdf=34 book=19 -->
#### Thời gian lan truyền tín hiệu

Thời gian lan truyền tín hiệu là thời gian cần để một tín hiệu phát ra từ một đầu dây lan truyền tới đầu dây khác, phụ thuộc vào chiều dài và cấu tạo dây dẫn. Tốc độ lan truyền tín hiệu chính là tốc độ truyền sóng điện từ. Tuy nhiên, trong môi trường kim loại hoặc sợi quang học, giá trị này sẽ nhỏ hơn tốc độ truyền sóng điện từ hay tốc độ ánh sáng trong môi trường chân không. Ta có:

$$T_S = l/(k*c), \text{ với}$$

- $T_S$ là thời gian lan truyền tín hiệu,
- $l$ là chiều dài dây dẫn,
- $c$ là tốc độ ánh sáng trong chân không (300.000.000m/s) và
- $k$ biểu thị hệ số giảm tốc độ truyền, được tính theo công thức:

$$k = \frac{1}{\sqrt{\varepsilon}}, \text{ với } \varepsilon \text{ là hằng số điện môi của lớp cách ly}$$

Đối với các loại cáp có lớp bọc cách ly là Polyethylen với hằng số điện môi $\varepsilon = 2.3$, ta có hệ số $k \approx 0.67$. Hệ số này cũng đúng với môi trường truyền là cáp quang và thường được dùng một cách tổng quát để tính toán giá trị tương đối của thời gian lan truyền tín hiệu trong nhiều phép đánh giá. Như vậy $T_S$ sẽ chỉ còn phụ thuộc vào chiều dài dây dẫn:

$$T_S \text{ (giây)} = l \text{ (mét)}/200.000.000$$

Lưu ý rằng, thời gian lan truyền tín hiệu không có quan hệ trực tiếp với tốc độ truyền thông. Tuy nhiên, tính năng thời gian của một hệ thống truyền thông phụ thuộc cả vào hai thông số này, trong khi một số phương pháp truyền thông đòi hỏi sự trao đổi ràng buộc giữa chúng. Ví dụ, ta không thể đồng thời tăng chiều dài dây dẫn và tốc độ truyền thông một cách tùy ý.

### 2.1.3 Tính năng thời gian thực

Tính năng thời gian thực là một trong những đặc trưng quan trọng nhất đối với các hệ thống tự động hóa nói chung và các hệ thống bus trường nói riêng. Sự hoạt động bình thường của một hệ thống kỹ thuật làm việc trong thời gian thực không chỉ phụ thuộc vào độ chính xác, đúng đắn của các kết quả đầu ra, mà còn phụ thuộc vào thời điểm đưa ra kết quả. Một hệ thống có tính năng thời gian thực không nhất thiết phải có phản ứng thật

<!-- PAGE pdf=35 book=20 -->
nhanh, mà quan trọng hơn là phải có phản ứng kịp thời đối với các yêu cầu, tác động bên ngoài. Như vậy, một hệ thống truyền thông có tính năng thời gian thực phải có khả năng truyền tải thông tin một cách tin cậy và kịp thời với yêu cầu của các đối tác truyền thông. Tính năng thời gian thực của một hệ thống điều khiển phân tán phụ thuộc rất nhiều vào hệ thống bus trường được dùng.

Để đảm bảo tính năng thời gian thực, một hệ thống bus phải có những đặc điểm sau đây:

- *Độ nhanh nhạy*: Tốc độ truyền thông hữu ích phải đủ nhanh để đáp ứng nhu cầu trao đổi dữ liệu trong một giải pháp cụ thể.
- *Tính tiền định*: Dự đoán trước được về thời gian phản ứng tiêu biểu và thời gian phản ứng chậm nhất với yêu cầu của từng trạm.
- *Độ tin cậy, kịp thời*: Đảm bảo tổng thời gian cần cho việc vận chuyển dữ liệu một cách tin cậy giữa các trạm nằm trong một khoảng xác định.
- *Tính bền vững*: Có khả năng xử lý sự cố một cách thích hợp để không gây hại thêm cho toàn bộ hệ thống.

Rõ ràng, khả năng thỏa mãn yêu cầu về thời gian thực phụ thuộc vào bài toán ứng dụng cụ thể. Một mạng công nghiệp có tính năng thời gian thực không có nghĩa là sẽ thích ứng với mọi ứng dụng đòi hỏi yêu cầu về thời gian thực. Nhiệm vụ của người tích hợp hệ thống là phải lựa chọn và thiết kế một giải pháp thích hợp để thỏa mãn yêu cầu này trên cơ sở phân tích các tính năng kỹ thuật liên quan, dưới điều kiện ràng buộc là giá thành chi phí.

## 2.2 Chế độ truyền tải

Chế độ truyền tải được hiểu là phương thức các bit dữ liệu được chuyển giữa các đối tác truyền thông. Nhìn nhận từ các góc độ khác nhau ta có thể phân biệt các chế độ truyền tải như sau:

- Truyền bit song song hoặc truyền bit nối tiếp
- Truyền đồng bộ hoặc không đồng bộ
- Truyền một chiều hay đơn công (*simplex*), hai chiều toàn phần, hai chiều đồng thời hay song công (*duplex, full-duplex*) hoặc hai chiều gián đoạn hay bán song công (*half-duplex*)
- Truyền tải dải cơ sở, truyền tải dải mang và truyền tải dải rộng.

<!-- PAGE pdf=36 book=21 -->
### 2.2.1 Truyền bit song song và truyền bit nối tiếp

#### Truyền bit song song

Phương pháp truyền bit song song (*Hình 2.5a*) được dùng phổ biến trong các bus nội bộ của máy tính như bus địa chỉ, bus dữ liệu và bus điều khiển. Tốc độ truyền tải phụ thuộc vào số các kênh dẫn, hay cũng chính là độ rộng của một bus song song, ví dụ 8 bit, 16 bit, 32 bit hay 64 bit. Chính vì nhiều bit được truyền đi đồng thời, vấn đề đồng bộ hóa tại nơi phát và nơi nhận tín hiệu phải được giải quyết. Điều này gây trở ngại lớn khi khoảng cách giữa các đối tác truyền thông tăng lên. Ngoài ra, giá thành cho các bus song song cũng là một yếu tố dẫn đến phạm vi ứng dụng của phương pháp truyền này chỉ hạn chế ở khoảng cách nhỏ, có yêu cầu rất cao về thời gian và tốc độ truyền.

#### Truyền bit nối tiếp

Với phương pháp truyền bi nối tiếp, từng bit được chuyển đi một cách tuần tự qua một đường truyền duy nhất (*Hình 2.5b*). Tuy tốc độ bit vì thế bị hạn chế, nhưng cách thực hiện lại đơn giản, độ tin cậy của dữ liệu cao. Tất cả các mạng truyền thông công nghiệp đều sử dụng phương pháp truyền này.

> **[HÌNH VẼ - Hình 2.5: Truyền bit song song (a) và truyền bit nối tiếp (b)]**
> - **Loại hình:** Sơ đồ khối minh họa phương thức truyền bit
> - **Các thành phần & nhãn chữ trong hình:** (a) Truyền bit song song: hai khối (bên phát và bên nhận) đặt cạnh nhau, giữa chúng có 8 đường dẫn song song, mỗi đường mang một bit với các giá trị từ trên xuống: 1, 0, 0, 1, 0, 1, 0, 1, mỗi đường có một mũi tên chỉ hướng sang khối bên nhận. (b) Truyền bit nối tiếp: hai khối (bên phát và bên nhận), nối với nhau bằng một đường dẫn duy nhất mang chuỗi bit "10010101" với một mũi tên chỉ sang khối bên nhận. Chú thích dưới hình: "(a) Truyền bit song song", "(b) Truyền bit nối tiếp".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Cùng một byte dữ liệu (8 bit 1-0-0-1-0-1-0-1) được truyền theo hai cách: (a) 8 bit đi đồng thời trên 8 kênh dẫn riêng (độ rộng bus 8 bit); (b) 8 bit đi tuần tự, lần lượt từng bit, trên một đường truyền duy nhất. Hướng truyền từ trái sang phải trong cả hai trường hợp.

Một mạng truyền thông công nghiệp có nhiệm vụ kết nối các thiết bị kỹ thuật có khả năng xử lý thông tin hay nói cách khác là xử lý dữ liệu. Những thiết bị đó dù tồn tại dưới dạng này hay dạng khác cũng đều là những máy tính, có bộ vi xử lý và hệ thống bus nội bộ song song. Vì vậy, để có thể dùng phương pháp truyền nối tiếp, ta cần các bộ chuyển đổi giữa bus song song và nối tiếp, như được minh họa trên *Hình 2.6*.

<!-- PAGE pdf=37 book=22 -->
> **[HÌNH VẼ - Hình 2.6: Nguyên tắc truyền bit nối tiếp]**
> - **Loại hình:** Sơ đồ khối
> - **Các thành phần & nhãn chữ trong hình:** Hai nhánh đối xứng (trái và phải), mỗi nhánh gồm từ trên xuống: một mũi tên hai chiều phía trên (nối tới bus nội bộ của thiết bị), khối chuyển đổi "Song song / Nối tiếp" (ô chữ nhật có đường chéo, phía trên ghi "Song song", phía dưới ghi "Nối tiếp"), mũi tên hai chiều, khối "Mã hóa/Giải mã". Ở giữa phía dưới là khối "Kênh truyền dẫn".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Mỗi nhánh: bus song song của thiết bị ↔ bộ chuyển đổi Song song/Nối tiếp ↔ Mã hóa/Giải mã ↔ (mũi tên hai chiều gấp khúc) ↔ Kênh truyền dẫn. Hai nhánh trái và phải đều nối vào cùng một "Kênh truyền dẫn" ở giữa. Ý nghĩa: dữ liệu từ bus nội bộ song song được chuyển đổi sang dạng nối tiếp, mã hóa rồi đưa lên kênh truyền dẫn; phía nhận làm ngược lại (giải mã, chuyển nối tiếp sang song song); trao đổi theo hai chiều.

### 2.2.2 Truyền đồng bộ và không đồng bộ

Sự phân biệt giữa chế độ truyền đồng bộ và không đồng bộ chỉ liên quan tới phương thức truyền bit nối tiếp. Vấn đề đặt ra ở đây là việc đồng bộ hóa giữa bên gửi và bên nhận dữ liệu, tức là vấn đề làm thế nào để bên nhận biết khi nào một tín hiệu trên đường truyền mang dữ liệu gửi và khi nào không.

Trong chế độ truyền đồng bộ, các đối tác truyền thông làm việc theo cùng một nhịp, tức với cùng tần số và độ lệch pha cố định. Có thể qui định một trạm có vai trò tạo nhịp và dùng một đường dây riêng mang nhịp đồng bộ cho các trạm khác. Biện pháp kinh tế hơn là dùng một phương pháp mã hóa bit thích hợp để bên nhận có thể tái tạo nhịp đồng bộ từ chính tín hiệu mang dữ liệu. Nếu phương pháp mã hóa bit không cho phép như vậy, thì có thể dùng kỹ thuật đóng gói dữ liệu và bổ sung một dãy bit mang thông tin đồng bộ hóa vào phần đầu mỗi gói dữ liệu. Lưu ý rằng, bên gửi và bên nhận chỉ cần hoạt động đồng bộ trong khi trao đổi dữ liệu.

Với chế độ truyền không đồng bộ, bên gửi và bên nhận không làm việc theo một nhịp chung. Dữ liệu trao đổi thường được chia thành từng nhóm 7 hoặc 8 bit, gọi là ký tự. Các ký tự được chuyển đi vào những thời điểm không đồng đều, vì vậy cần thêm hai bit để đánh dấu khởi đầu và kết thúc cho mỗi ký tự. Việc đồng bộ hóa được thực hiện với từng ký tự. Ví dụ, các mạch UART (*Universal Asynchronous Receiver/Transmiter*) thông dụng dùng bức điện 11 bit, bao gồm 8 bit ký tự, 2 bit khởi đầu cũng như kết thúc và 1 bit kiểm tra lỗi chẵn lẻ.

<!-- PAGE pdf=38 book=23 -->
### 2.2.3 Truyền một chiều và truyền hai chiều

Tương tự như các đường giao thông, một đường truyền dữ liệu có khả năng hoặc làm việc dưới chế độ một chiều, hai chiều toàn phần hoặc hai chiều gián đoạn, như *Hình 2.7* minh họa. Chế độ truyền này ít phụ thuộc vào tính chất vật lý của môi trường truyền dẫn, mà phụ thuộc vào phương pháp truyền dẫn tín hiệu, chuẩn truyền dẫn (RS-232, RS-422, RS-485, ...) và vào cấu hình của hệ thống truyền dẫn.

Trong chế độ truyền một chiều, thông tin chỉ được chuyển đi theo một chiều, một trạm chỉ có thể đóng vai trò hoặc bên phát (*transmitter*) hoặc bên nhận thông tin (*receiver*) trong suốt quá trình giao tiếp. Có thể nêu một vài ví dụ trong kỹ thuật máy tính sử dụng chế độ truyền này như giao diện giữa bàn phím, chuột hoặc màn hình với máy tính. Các hệ thống phát thanh và truyền hình cũng là những ví dụ tiêu biểu. Hiển nhiên, chế độ truyền một chiều hầu như không có vai trò đối với mạng công nghiệp.

> **[HÌNH VẼ - Hình 2.7: Truyền simplex, half-duplex và duplex]**
> - **Loại hình:** Sơ đồ khối minh họa chế độ truyền
> - **Các thành phần & nhãn chữ trong hình:** Ba sơ đồ xếp từ trên xuống:
>   - a) Simplex: khối "Bộ phát" (trái) → khối "Bộ thu" (phải); trên mũi tên ghi chuỗi bit "10110101".
>   - b) Half-duplex: khối "Bộ thu phát" (trái) và khối "Bộ thu phát" (phải); mũi tên liền nét từ trái sang phải mang "10110101", và mũi tên nét đứt từ phải sang trái.
>   - c) Duplex: khối "Bộ thu phát" (trái) và khối "Bộ thu phát" (phải); mũi tên liền nét từ trái sang phải mang "10110101", và mũi tên liền nét từ phải sang trái mang "10101010".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Simplex: thông tin chỉ đi một chiều từ bộ phát sang bộ thu. Half-duplex: hai trạm đều là bộ thu phát, dữ liệu đi theo cả hai chiều nhưng luân phiên, không cùng một lúc (chiều ngược lại được vẽ nét đứt). Duplex: hai trạm thu phát gửi và nhận đồng thời theo cả hai chiều (hai mũi tên liền nét mang hai chuỗi dữ liệu khác nhau cùng lúc).

Chế độ truyền hai chiều gián đoạn cho phép mỗi trạm có thể tham gia gửi hoặc nhận thông tin, nhưng không cùng một lúc. Nhờ vậy thông tin được trao đổi theo cả hai chiều luân phiên trên cùng một đường truyền vật lý. Một ưu điểm của chế độ này là không đòi hỏi cấu hình hệ thống phức tạp lắm, trong khi có thể đạt được tốc độ truyền tương đối cao. Một trạm có cả một bộ phát và một bộ thu; thuật ngữ nhân tạo *transceiver* được hình thành từ hai chữ *<u>trans</u>mitter* và *re<u>ceiver</u>* ghép lại. Trong khi bộ phát làm việc thì bộ thu phải nghỉ và ngược lại. Do đặc tính này, chế độ truyền hai chiều gián đoạn thích hợp với kiểu liên kết điểm-nhiều điểm cũng như

<!-- PAGE pdf=39 book=24 -->
kiểu nhiều điểm, hay nói cách khác là thích hợp đối với cấu trúc bus. Trong một hệ thống bus, trạm nào cũng có quyền phát nên cần một phương pháp phân chia thời gian - tức phương pháp truy nhập bus - để tránh xung đột tín hiệu. Trong khi một trạm phát thì tất cả các trạm khác phải được giữ trong trạng thái thu nhận tín hiệu. Chế độ truyền này được sử dụng phổ biến trong mạng công nghiệp, ví dụ với chuẩn RS-485.

Với chế độ truyền hai chiều toàn phần mỗi trạm đều có thể gửi và nhận thông tin cùng một lúc. Thực chất, chế độ này chỉ khác với chế độ hai chiều gián đoạn ở chỗ phải sử dụng hai đường truyền riêng biệt cho thu và phát, tức là khác ở cấu hình hệ thống truyền thông. Dễ dàng nhận thấy, chế độ truyền hai chiều toàn phần chỉ thích hợp với kiểu liên kết điểm-điểm, hay nói cách khác là phù hợp với cấu trúc mạch vòng và cấu trúc hình sao.

### 2.2.4 Truyền tải dải cơ sở, dải mang và dải rộng

#### Truyền tải dải cơ sở

Một tín hiệu mang một nguồn thông tin có thể biểu diễn bằng tổng của nhiều dao động có tần số khác nhau nằm trong một phạm vi hẹp, được gọi là dải tần cơ sở hay dải hẹp. Tín hiệu được truyền đi cũng chính là tín hiệu được tạo ra sau khi mã hóa bit, nên có tần số cố định hoặc nằm trong một khoảng hẹp nào đó, tùy thuộc vào phương pháp mã hóa bit. Ví dụ có thể qui định mức tín hiệu cao ứng với bit 0 và mức tín hiệu thấp ứng với bit 1. Tần số của tín hiệu thường nhỏ hơn, hoặc cùng lắm là tương đương với tần số nhịp bus. Tuy nhiên, trong một nhịp (có thể tương đương hoặc không tương đương với chu kỳ của tín hiệu), chỉ có thể truyền đi một bit duy nhất. Có nghĩa là, đường truyền chỉ có thể mang một kênh thông tin duy nhất, mọi thành viên trong mạng phải phân chia thời gian để sử dụng đường truyền. Tốc độ truyền tải vì thế tuy có bị hạn chế, nhưng phương pháp này dễ thực hiện và tin cậy, được dùng chủ yếu trong các hệ thống mạng truyền thông công nghiệp.

#### Truyền tải dải mang

Trong một số trường hợp, dải tần cơ sở không tương thích trong môi trường làm việc. Ví dụ, tín hiệu có các tần số này có thể bức xạ nhiễu ảnh hưởng tới hoạt động của các thiết bị điện tử khác, hoặc ngược lại, bị các thiết bị khác gây nhiễu. Để khắc phục tình trạng này, người ta sử một tín hiệu khác - gọi là *tín hiệu mang*, có tần số nằm trong một dải tần thích

<!-- PAGE pdf=40 book=25 -->
hợp - gọi là *dải mang*. Dải tần này thường lớn hơn nhiều so với tần số nhịp. Dữ liệu cần truyền tải sẽ dùng để điều chế tần số, biên độ hoặc pha của tín hiệu mang. Bên nhận sẽ thực hiện quá trình giải điều chế để hồi phục thông tin nguồn. Khác với truyền tải dải rộng nêu dưới đây, phương thức truyền tải dải mang chỉ áp dụng cho một kênh truyền tin duy nhất, giống như truyền tải dải cơ sở.

#### Truyền tải dải rộng

Một tín hiệu có thể chứa đựng nhiều nguồn thông tin khác nhau bằng cách sử dụng kết hợp một cách thông minh nhiều thông số thông tin. Ví dụ một tín hiệu phức tạp có thể là tổng hợp bằng phương pháp xếp chồng từ nhiều tín hiệu thành phần có tần số khác nhau mang các nguồn thông tin khác nhau.

Sau khi nhiều nguồn thông tin khác nhau đã được mã hoá bit, mỗi tín hiệu được tạo ra sẽ dùng để điều biến một tín hiệu khác, thường có tần số lớn hơn nhiều, gọi là *tín hiệu mang*. Các tín hiệu mang đã được điều biến có tần số khác nhau, nên có thể pha trộn, xếp chồng thành một tín hiệu duy nhất có phổ tần trải rộng. Tín hiệu này cuối cùng lại được dùng để điều biến một tín hiệu mang khác. Tín hiệu thu được từ khâu này mới được truyền đi. Đây chính là kỹ thuật dồn kênh phân tần trong truyền tải thông tin, nhằm mục đích sử dụng hiệu quả hơn đường truyền. Phía bên nhận sẽ thực hiện việc giải điều biến và phân kênh, hồi phục các tín hiệu mang các nguồn thông tin khác nhau.

Phương thức truyền tải dải rộng và kỹ thuật dồn kênh được dùng rộng rãi trong các mạng viễn thông bởi tốc độ cao và khả năng truyền song song nhiều nguồn thông tin. Tuy nhiên, vì đặc điểm phạm vi mạng, lý do giá thành thực hiện và tính năng thời gian, truyền tải băng rộng cũng như kỹ thuật dồn kênh hầu như không đóng vai trò gì trong các hệ thống truyền thông công nghiệp.

<!-- PAGE pdf=41 book=26 -->
## 2.3 Cấu trúc mạng - Topology

Cấu trúc mạng liên quan tới tổ chức và phương thức phối hợp hoạt động giữa các thành phần trong một hệ thống mạng. Cấu trúc mạng ảnh hưởng tới nhiều tính năng kỹ thuật, trong đó có độ tin cậy của hệ thống Trước khi tìm hiểu về các cấu trúc thông dụng trong mạng truyền thông công nghiệp, một số định nghĩa cơ bản được đưa ra dưới đây.

#### Liên kết

*Liên kết* (*link*) là mối quan hệ vật lý hoặc logic giữa hai hoặc nhiều đối tác truyền thông. Đối với liên kết vật lý, các đối tác chính là các *trạm truyền thông* được liên kết với nhau qua một môi trường vật lý. Ví dụ các thẻ nối mạng trong máy tính điều khiển, các bộ xử lý truyền thông của PLC hoặc các bộ lặp đều là các đối tác vật lý. Trong trường hợp này, tương ứng với một nút mạng chỉ có một đối tác duy nhất.

Khái niệm liên kết logic có thể được hiểu theo hai nghĩa. Thứ nhất, một đối tác truyền thông không nhất thiết phải là một thiết bị phần cứng, mà có thể là một chương trình hệ thống hay một chương trình ứng dụng trên một trạm, nên quan hệ giữa các đối tác này chỉ mang tính chất logic. Như vậy, tương ứng với một đối tác vật lý thường có nhiều đối tác logic, cũng như nhiều mối liên kết logic được xây dựng trên cơ sở một mối liên kết vật lý. Theo nghĩa thứ hai, mặc dù bản thân các đối tác vẫn là các thiết bị phần cứng, nhưng quan hệ của chúng về mặt logic hoàn toàn khác với quan hệ về mặt vật lý.

Có thể phân biệt các kiểu liên kết sau đây:

- *Liên kết điểm-điểm* (*point-to-point*): Một mối liên kết chỉ có hai đối tác tham gia. Nếu xét về mặt vật lý thì với một đường truyền chỉ nối được hai trạm với nhau. Để xây dựng một mạng truyền thông trên cơ sở này sẽ cần nhiều đường truyền riêng biệt.
- *Liên kết điểm-nhiều điểm (multi-drop):* Trong một mối liên kết có nhiều đối tác tham gia, tuy nhiên chỉ một đối tác cố định duy nhất (trạm chủ) có khả năng phát trong khi nhiều đối tác còn lại (các trạm tớ) thu nhận thông tin cùng một lúc. Việc giao tiếp theo chiều ngược lại từ trạm tớ tới trạm chủ chỉ được thực hiện theo kiểu điểm-điểm. Xét về mặt vật lý, nhiều đối tác có thể được nối với nhau qua một cáp chung duy nhất.

<!-- PAGE pdf=42 book=27 -->
- *Liên kết nhiều điểm* (*multipoint*): Trong một mối liên kết có nhiều đối tác tham gia và có thể trao đổi thông tin qua lại tự do theo bất kỳ hướng nào. Bất cứ một đối tác nào cũng có quyền phát và bất cứ trạm nào cũng nghe được. Cũng như kiểu liên kết điểm-nhiều điểm, có thể sử dụng một cáp dẫn duy nhất để nối mạng giữa các đối tác.

Một hệ thống truyền thông không nhất thiết phải hỗ trợ tất cả các kiểu liên kết như trên. Đương nhiên, khả năng liên kết điểm-nhiều điểm bao hàm khả năng liên kết điểm-điểm cũng như liên kết nhiều điểm bao hàm hai khả năng còn lại. Khả năng liên kết nhiều điểm là đặc trưng của mạng truyền thông công nghiệp.

#### Topology

*Topology* là *cấu trúc liên kết* của một mạng, hay nói cách khác chính là tổng hợp của các liên kết. Topology có thể hiểu là cách sắp xếp, tổ chức về mặt vật lý của mạng, nhưng cũng có thể là cách sắp xếp logic của các nút mạng, cách định nghĩa về tổ chức logic các mối liên kết giữa các nút mạng. Tuy hai khái niệm *topology* và *cấu trúc mạng* không hoàn toàn giống nhau, trong thực tế chúng được dùng với nghĩa tương đương. Cũng một phần vì vấn đề ngôn ngữ, thuật ngữ sau sẽ được dùng trong phạm vi cuốn sách này.

Có thể phân biệt các dạng cấu trúc cơ bản là bus, mạch vòng (tích cực) và hình sao. Một số cấu trúc phức tạp hơn, ví dụ cấu trúc cây, đều có thể xây dựng trên cơ sở phối hợp ba cấu trúc cơ bản này.

### 2.3.1 Cấu trúc bus

Trong cấu trúc đơn giản này, tất cả các thành viên của mạng đều được nối trực tiếp với một đường dẫn chung. Đặc điểm cơ bản của cấu trúc bus là việc sử dụng chung một đường dẫn duy nhất cho tất cả các trạm, vì thế tiết kiệm được cáp dẫn và công lắp đặt.

Có thể phân biệt ba kiểu cấu hình trong cấu trúc bus: *daisy-chain* và *trunk-line/drop-line* và *mạch vòng không tích cực* (*Hình 2.8*). Hai cấu hình đầu cũng được xếp vào kiểu *cấu trúc đường thẳng*, bởi hai đầu đường truyền không khép kín.

Với daisy-chain, mỗi trạm được nối mạng trực tiếp tại giao lộ của hai đoạn dây dẫn, không qua một đoạn dây nối phụ nào. Ngược lại, trong cấu hình trunk-line/drop-line, mỗi trạm được nối qua một đường nhánh (*drop-*

<!-- PAGE pdf=43 book=28 -->
*line*) để đến đường trục (*trunk-line*). Còn mạch vòng không tích cực thực chất chỉ khác với trunk-line/drop-line ở chỗ đường truyền được khép kín.

Bên cạnh việc tiết kiệm dây dẫn thì tính đơn giản, dễ thực hiện là những ưu điểm chính của cấu trúc bus, nhờ vậy mà cấu trúc này phổ biến nhất trong các hệ thống mạng truyền thông công nghiệp. Trường hợp một trạm không làm việc (do hỏng hóc, do cắt nguồn,...) không ảnh hưởng tới phần mạng còn lại. Một số hệ thống còn cho việc tách một trạm ra khỏi mạng hoặc thay thế một trạm trong khi cả hệ thống vẫn hoạt động bình thường.

Tuy nhiên việc dùng chung một đường dẫn đòi hỏi một phương pháp phân chia thời gian sử dụng thích hợp để tránh xung đột tín hiệu - gọi là phương pháp *truy nhập môi trường* hay *truy nhập bus*. Nguyên tắc truyền thông được thực hiện như sau: tại một thời điểm nhất định chỉ có một thành viên trong mạng được gửi tín hiệu, còn các thành viên khác chỉ có quyền nhận.

> **[HÌNH VẼ - Hình 2.8: Các cấu trúc dạng bus]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (topology)
> - **Các thành phần & nhãn chữ trong hình:**
>   - a) daisy-chain: 4 trạm (ô chữ nhật) xếp thành hàng ngang, nối tiếp nhau bằng các đoạn dây hình vòng cung; nhãn "Các đoạn dây dẫn" với 3 mũi tên chỉ vào 3 đoạn dây nối giữa các trạm liền kề.
>   - b) trunk-line/drop-line: một đường trục nằm ngang ghi nhãn "trunk-line"; 3 trạm (ô chữ nhật) bên dưới, mỗi trạm nối lên đường trục qua một đoạn dây nhánh thẳng đứng ghi nhãn "drop-line" (3 nhãn "drop-line"); điểm nối trên đường trục được đánh dấu bằng ô vuông nhỏ.
>   - c) mạch vòng không tích cực: một đường dẫn khép kín hình chữ nhật bo tròn góc; 8 trạm (ô chữ nhật) nối vào vòng qua các đoạn nhánh ngắn: 2 trạm phía trên, 2 trạm phía dưới, 2 trạm bên trái, 2 trạm bên phải; điểm nối trên vòng được đánh dấu bằng ô vuông nhỏ.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** (a) Mỗi trạm được nối trực tiếp tại giao lộ của hai đoạn dây dẫn, không qua đoạn dây nối phụ nào. (b) Mỗi trạm nối qua một đường nhánh (drop-line) đến đường trục (trunk-line); (a) và (b) thuộc cấu trúc đường thẳng vì hai đầu đường truyền không khép kín. (c) Giống trunk-line/drop-line nhưng đường truyền được khép kín thành vòng; các trạm vẫn nối vào vòng qua đường nhánh.

<!-- PAGE pdf=44 book=29 -->
Ngoài việc cần phải kiểm soát truy nhập môi trường, cấu trúc bus có những nhược điểm sau:

- Một tín hiệu gửi đi có thể tới tất cả các trạm và theo một trình tự không kiểm soát được, vì vậy phải thực hiện phương pháp gán địa chỉ (logic) theo kiểu thủ công cho từng trạm. Trong thực tế, công việc gán địa chỉ này gây ra không ít khó khăn.
- Tất cả các trạm đều có khả năng phát và phải luôn luôn "nghe" đường dẫn để phát hiện ra một thông tin có phải gửi cho mình hay không, nên phải được thiết kế sao cho đủ tải với số trạm tối đa. Đây chính là lý do phải hạn chế số trạm trong một đoạn mạng. Khi cần mở rộng mạng, phải dùng thêm các bộ lặp.
- Chiều dài dây dẫn thường tương đối dài, vì vậy đối với cấu trúc đường thẳng xảy ra hiện tượng phản xạ tại mỗi đầu dây làm giảm chất lượng của tín hiệu. Để khắc phục vấn đề này người ta chặn hai đầu dây bằng hai trở đầu cuối. Việc sử dụng các trở đầu cuối cũng làm tăng tải của hệ thống.
- Trường hợp đường dẫn bị đứt, hoặc do ngắn mạch trong phần kết nối bus của một trạm bị hỏng đều dẫn đến ngừng hoạt động của cả hệ thống. Việc định vị lỗi ở đây cũng gặp rất nhiều khó khăn.
- Cấu trúc đường thẳng, liên kết đa điểm gây khó khăn trong việc áp dụng các công nghệ truyền tín hiệu mới như sử dụng cáp quang.

Một số ví dụ mạng công nghiệp tiêu biểu có cấu trúc bus là PROFIBUS, CAN, WorldFIP, Foundation Fieldbus, LonWorks, AS-i và Ethernet.

### 2.3.2 Cấu trúc mạch vòng (tích cực)

Cấu trúc mạch vòng được thiết kế sao cho các thành viên trong mạng được nối từ điểm này đến điểm kia một cách tuần tự trong một mạch vòng khép kín. Mỗi thành viên đều tham gia tích cực vào việc kiểm soát dòng tín hiệu. Khác với cấu trúc đường thẳng, ở đây tín hiệu được truyền đi theo một chiều qui định. Mỗi trạm nhận được dữ liệu từ trạm đứng trước và chuyển tiếp sang trạm lân cận đứng sau. Quá trình này được lặp lại tới khi dữ liệu quay trở về trạm đã gửi, nó sẽ được hủy bỏ.

Ưu điểm cơ bản của mạng cấu trúc theo kiểu này là mỗi một nút đồng thời có thể là một bộ khuếch đại, do vậy khi thiết kế mạng theo kiểu cấu trúc vòng có thể thực hiện với khoảng cách và số trạm rất lớn. Mỗi trạm có khả năng vừa nhận vừa phát tín hiệu cùng một lúc. Bởi mỗi thành viên

<!-- PAGE pdf=45 book=30 -->
ngăn cách mạch vòng ra làm hai phần, và tín hiệu chỉ được truyền theo một chiều, nên biện pháp tránh xung đột tín hiệu thực hiện đơn giản hơn.

> **[HÌNH VẼ - Hình 2.9: Cấu trúc mạch vòng]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (topology mạch vòng), gồm hai hình con a) và b).
> - **Các thành phần & nhãn chữ trong hình:**
>   - a) "Không có điều khiển trung tâm": 8 trạm (hình chữ nhật trống, không nhãn) nối tuần tự trên một mạch vòng khép kín (2 trạm ở trên, 2 trạm bên trái, 2 trạm bên phải, 2 trạm ở dưới); ở giữa có mũi tên vòng tròn chỉ chiều truyền tín hiệu (theo chiều kim đồng hồ).
>   - b) "Có điều khiển trung tâm": một trạm có nhãn "Master" (khung viền kép, đặt ở trên cùng của vòng) và 6 trạm khác (hình chữ nhật trống: 2 bên trái, 2 bên phải, 2 ở dưới) nối tuần tự trên mạch vòng khép kín; ở giữa có mũi tên vòng tròn chỉ chiều truyền (theo chiều kim đồng hồ).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Các trạm được nối điểm-điểm tuần tự thành mạch vòng khép kín, tín hiệu đi theo một chiều qui định. Ở a) các trạm bình đẳng, tự phân chia việc kiểm soát đường dẫn; ở b) trạm Master (trạm chủ) đảm nhiệm vai trò kiểm soát việc truy nhập đường dẫn.

Trên *Hình 2.9* có hai kiểu mạch vòng được minh hoạ:

- Với kiểu mạch vòng không có điều khiển trung tâm, các trạm đều bình đẳng như nhau trong quyền nhận và phát tín hiệu. Như vậy việc kiểm soát đường dẫn sẽ do các trạm tự phân chia.
- Với kiểu có điều khiển trung tâm, một trạm chủ sẽ đảm nhiệm vai trò kiểm soát việc truy nhập đường dẫn.

Cấu trúc mạch vòng thực chất dựa trên cơ sở liên kết điểm-điểm, vì vậy thích hợp cho việc sử dụng các phương tiện truyền tín hiệu hiện đại như cáp quang, tia hồng ngoại, v.v. Việc gán địa chỉ cho các thành viên trong mạng cũng có thể do một trạm chủ thực hiện một cách hoàn toàn tự động, căn cứ vào thứ tự sắp xếp vật lý của các trạm trong mạch vòng.

Một ưu điểm tiếp theo của cấu trúc mạch vòng là khả năng xác định vị trí xảy ra sự cố, ví dụ đứt dây hay một trạm ngừng làm việc. Tuy nhiên, sự hoạt động bình thường của mạng còn trong trường hợp này chỉ có thể tiếp tục với một đường dây dự phòng như ở FDDI. *Hình 2.10* mô tả cách giải quyết trong trường hợp sự cố do đường dây (a) và sự cố tại một trạm (b).

Trong trường hợp thứ nhất, các trạm lân cận với điểm xảy ra sự cố sẽ tự phát hiện lỗi đường dây và tự động chuyển mạch sang đường dây phụ, đi vòng qua vị trí bị lỗi (*by-pass*). Đường cong in nét đậm biểu diễn mạch kín sau khi dùng biện pháp by-pass. Trong trường hợp thứ hai, khi một trạm bị hỏng, hai trạm lân cận sẽ tự đấu tắt, chuyển sang cấu hình giống như daisy-chain.

<!-- PAGE pdf=46 book=31 -->
> **[HÌNH VẼ - Hình 2.10: Xử lý sự cố trong mạch vòng đúp]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (mạch vòng đúp – hai đường dây chính và phụ), gồm hai hình con a) và b).
> - **Các thành phần & nhãn chữ trong hình:**
>   - a) "By-pass sự cố đường dây giữa 1 và 2": 8 trạm đánh số 1–8 (1, 2 ở trên; 3, 4 bên phải; 5, 6 ở dưới; 7, 8 bên trái) nối trên mạch vòng đúp; ký hiệu tia sét/nổ (sự cố) trên đoạn dây giữa trạm 1 và trạm 2; mũi tên nhỏ từ 1 sang 2; đường cong nét đậm bên ngoài với mũi tên chỉ chiều đi vòng qua tất cả các trạm.
>   - b) "Đấu tắt do sự cố tại trạm 3": 8 trạm đánh số 1–8; trạm 3 có ký hiệu tia sét/nổ (trạm bị hỏng); mũi tên hai chiều (→ và ←) giữa trạm 1 và trạm 2; đường nét đậm đi vòng từ trạm 2 qua 1, 8, 7, 6, 5 tới trạm 4 rồi quay lại (trạm 4 đấu tắt, mũi tên quay đầu tại trạm 4), bỏ qua trạm 3.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** a) Khi đứt dây giữa 1 và 2, các trạm lân cận (1 và 2) tự phát hiện lỗi đường dây và tự động chuyển mạch sang đường dây phụ, đi vòng qua vị trí bị lỗi (by-pass); đường cong nét đậm là mạch kín sau khi by-pass. b) Khi trạm 3 bị hỏng, hai trạm lân cận (2 và 4) tự đấu tắt, mạng chuyển sang cấu hình giống như daisy-chain.

Một kỹ thuật khác được áp dụng xử lý sự cố tại một trạm là dùng các bộ chuyển mạch by-pass tự động, như minh họa trên *Hình 2.11*. Mỗi trạm thiết bị sẽ được đấu với mạch vòng nhờ bộ chuyển mạch này. Trong trường hợp sự cố xảy ra, bộ chuyển mạch sẽ tự động phát hiện và ngắn mạch, bỏ qua thiết bị được nối mạng qua nó.

Cấu trúc mạch vòng được sử dụng trong một số hệ thống có độ tin cậy cao như INTERBUS, Token-Ring (IBM) và đặc biệt là FDDI.

> **[HÌNH VẼ - Hình 2.11: Sử dụng bộ chuyển mạch by-pass trong mạch vòng]**
> - **Loại hình:** Sơ đồ khối (nguyên lý bộ chuyển mạch by-pass), gồm hai hình con a) và b).
> - **Các thành phần & nhãn chữ trong hình:** "Thiết bị" (hộp phía trên), "Bộ chuyển mạch by-pass" (khối bo tròn phía dưới, có chú thích chỉ vào cả hai hình); "a) Trước khi xảy ra sự cố"; "b) Sau khi xảy ra sự cố"; ký hiệu tia sét/nổ ở phần nối thiết bị trong hình b).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** a) Tín hiệu trên mạch vòng đi từ trái vào bộ chuyển mạch, được dẫn lên thiết bị (mũi tên đi lên) rồi quay xuống và tiếp tục sang phải – thiết bị nằm trong mạch vòng. b) Khi thiết bị gặp sự cố, bộ chuyển mạch by-pass tự động ngắn mạch: tín hiệu đi thẳng từ trái sang phải qua bộ chuyển mạch, bỏ qua thiết bị.

### 2.3.3 Cấu trúc hình sao

*Cấu trúc hình sao* là một cấu trúc mạng có một trạm trung tâm quan trọng hơn tất cả các nút khác, nút này sẽ điều khiển hoạt động truyền thông của toàn mạng. Các thành viên khác được kết nối gián tiếp với nhau qua trạm trung tâm. Tương tự như cấu trúc mạch vòng, có thể nhận thấy ở đây kiểu liên kết về mặt vật lý là điểm-điểm. Tuy nhiên, liên kết về mặt logic vẫn có thể là nhiều điểm. Nếu trạm trung tâm đóng vai trò tích cực,

<!-- PAGE pdf=47 book=32 -->
nó có thể đảm đương nhiệm vụ kiểm soát toàn bộ việc truyền thông của mạng, còn nếu không sẽ chỉ như một bộ chuyển mạch.

Một nhược điểm của cấu trúc hình sao là sự cố ở trạm trung tâm sẽ làm tê liệt toàn bộ các hoạt động truyền thông trong mạng. Vì vậy, trạm trung tâm thường phải có độ tin cậy rất cao. Người ta phân biệt giữa hai loại trạm trung tâm: trạm tích cực và trạm thụ động. Một trạm thụ động chỉ có vai trò trung chuyển thông tin, trong khi một trạm tích cực kiểm soát toàn bộ các hoạt động giao tiếp trong mạng.

Một nhược điểm tiếp theo của cấu trúc hình sao là tốn dây dẫn, nếu như khoảng trung bình giữa các trạm nhỏ hơn khoảng cách từ chúng tới trạm trung tâm. Đương nhiên, trong các hệ thống viễn thông không thể tránh khỏi phải dùng cấu trúc này. Đối với mạng truyền thông công nghiệp, cấu trúc hình sao tìm thấy trong các phạm vi nhỏ, ví dụ các bộ chia, thường dùng vào mục đích mở rộng các cấu trúc khác. Lưu ý rằng, trong nhiều trường hợp một mạng cấu trúc hình sao về mặt vật lý lại có cấu trúc logic như một hệ bus, bởi các trạm vẫn có thể tự do liên lạc như không có sự tồn tại của trạm trung tâm. Chính các hệ thống mạng Ethernet công nghiệp ngày nay sử dụng phổ biến cấu trúc này kết hợp với kỹ thuật chuyển mạch và phương pháp truyền dẫn tốc độ cao.

> **[HÌNH VẼ - Hình 2.12: Cấu trúc hình sao]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (topology hình sao).
> - **Các thành phần & nhãn chữ trong hình:** Một trạm trung tâm ở giữa (ô vuông tô xám, đánh dấu "*") và 6 trạm thành viên (hình chữ nhật trống, không nhãn): 3 trạm ở hàng trên, 3 trạm ở hàng dưới.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Mỗi trạm thành viên nối trực tiếp bằng một đường riêng (liên kết điểm-điểm) tới trạm trung tâm; các trạm thành viên không nối trực tiếp với nhau mà liên lạc gián tiếp qua trạm trung tâm.

### 2.3.4 Cấu trúc cây

Cấu trúc cây thực chất không phải là một cấu trúc cơ bản. Một mạng có cấu trúc cây chính là sự liên kết của nhiều mạng con có cấu trúc đường thẳng, mạch vòng hoặc hình sao như *Hình 2.13* minh họa. Đặc trưng của cấu trúc cây là sự phân cấp đường dẫn. Để chia từ đường trục ra các đường nhánh, có thể dùng các bộ nối tích cực (*active coupler*), hoặc nếu

<!-- PAGE pdf=48 book=33 -->
muốn tăng số trạm cũng như phạm vi của một mạng đồng nhất có thể dùng các bộ lặp (*repeater*). Trong trường hợp các mạng con này hoàn toàn khác loại thì phải dùng tới các bộ liên kết mạng khác như *bridge*, *router* và *gateway*. Một số hệ thống cho phép xây dựng cấu trúc cây cho một mạng đồng nhất là LonWorks, DeviceNet và AS-i.

> **[HÌNH VẼ - Hình 2.13: Cấu trúc cây]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (topology cây – kết hợp đường thẳng, hình sao và mạch vòng).
> - **Các thành phần & nhãn chữ trong hình:** "bộ nối", "bộ lặp", "bộ nối sao", "bộ nối vòng"; các trạm (hình chữ nhật trống, không nhãn); các điểm nối rẽ nhánh (chấm đen) trên đường bus.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:**
>   - Đường trục nằm ngang ở trên cùng: bên trái có 3 trạm nối vào đường trục qua các điểm rẽ nhánh (cấu trúc đường thẳng/bus); tiếp theo là "bộ nối" trên đường trục, rồi "bộ lặp" (repeater), rồi "bộ nối sao" ở bên phải.
>   - Từ "bộ nối" một đường nhánh đi xuống theo chiều dọc: có 2 trạm nối vào nhánh này qua các điểm rẽ nhánh, cuối nhánh là "bộ nối vòng" dẫn tới một mạch vòng nhỏ có 2 trạm nối vào.
>   - Từ "bộ nối sao" có 3 trạm nối trực tiếp theo kiểu hình sao.
>   - Ý nghĩa: cấu trúc cây là sự liên kết nhiều mạng con (đường thẳng, mạch vòng, hình sao), đặc trưng bởi sự phân cấp đường dẫn từ đường trục ra các đường nhánh.

## 2.4 Kiến trúc giao thức

Đối với mỗi hệ thống truyền thông, kiến trúc giao thức là cơ sở cho việc tìm hiểu các dịch vụ cũng như hình thức giao tiếp trong hệ thống. Kiến trúc giao thức là một vấn đề tương đối trừu tượng, vì vậy cần được trình bày kỹ lưỡng dưới đây.

### 2.4.1 Dịch vụ truyền thông

Một hệ thống truyền thông cung cấp *dịch vụ truyền thông* cho các thành viên tham gia nối mạng. Các dịch vụ đó được dùng cho việc thực hiện các nhiệm vụ khác nhau như trao đổi dữ liệu, báo cáo trạng thái, tạo lập cấu hình và tham số hóa thiết bị trường, giám sát thiết bị và cài đặt chương trình. Các dịch vụ truyền thông do nhà cung cấp hệ thống truyền thông thực hiện bằng phần cứng hoặc phần mềm. Việc khai thác các dịch vụ đó từ phía người sử dụng phải thông qua phần mềm giao diện mạng, để tạo lập các chương trình ứng phần mềm dụng, ví dụ chương trình điều khiển, giao diện người-máy (HMI) và điều khiển giám sát (SCADA). Các giao diện mạng này có thể được cài đặt sẵn trên các công cụ phần mềm chuyên dụng (ví dụ phần mềm lập trình PLC, phần mềm SCADA, phần

<!-- PAGE pdf=49 book=34 -->
mềm quản lý mạng), hoặc qua các thư viện phần mềm phổ thông khác dưới dạng các *hàm dịch vụ* (ví dụ với C/C++, VisualBasic, Delphi, OLE/DDE).

Mỗi hệ thống truyền thông khác nhau có thể qui định một chuẩn riêng về tập hợp các dịch vụ truyền thông của mình. Ví dụ PROFIBUS định nghĩa các hàm dịch vụ khác so với INTERBUS hay ControlNet. Một phần mềm chuyên dụng không nhất thiết phải hỗ trợ toàn bộ các dịch vụ truyền thông của một hệ thống, nhưng cũng có thể cùng một lúc hỗ trợ nhiều hệ thống truyền thông khác nhau. Ví dụ với một công cụ phần mềm SCADA ta có thể đồng thời khai thác dữ liệu từ các đầu đo hay các PLC liên kết với các bus trường khác nhau, nhưng không cần tới dịch vụ hỗ trợ cài đặt chương trình điều khiển cho các PLC.

Có thể phân loại dịch vụ truyền thông dựa theo các cấp khác nhau: các dịch vụ sơ cấp (ví dụ tạo và ngắt nối), dịch vụ cấp thấp (ví dụ trao đổi dữ liệu) và các dịch vụ cao cấp (tạo lập cấu hình, báo cáo trạng thái). Một dịch vụ ở cấp cao hơn có thể sử dụng các dịch vụ cấp thấp để thực hiện chức năng của nó. Ví dụ dịch vụ tạo lập cấu hình hay báo cáo trạng thái cuối cùng cũng phải sử dụng dịch vụ trao đổi dữ liệu để thực hiện chức năng của mình. Mặt khác, trao đổi dữ liệu thường đòi hỏi tạo và ngắt nối. Phân cấp dịch vụ truyền thông còn có ý nghĩa là tạo sự linh hoạt cho phía người sử dụng. Tùy theo nhu cầu về độ tiện lợi hay hiệu suất trao đổi thông tin mà người ta có thể quyết định sử dụng một dịch vụ ở cấp nào.

Việc thực hiện tất cả các dịch vụ được dựa trên các *nguyên hàm dịch vụ* (*service primitive*), gồm có:

- Yêu cầu (*request*) dịch vụ, ký hiệu là *.req*, ví dụ *connect.req*
- Chỉ thị (*indication*) nhận lời phục vụ, ký hiệu là *.ind*, ví dụ *connect.ind*
- Đáp ứng (*response*) dịch vụ, ký hiệu là *.res*, ví dụ *connect.res*
- Xác nhận (*confirmation*) đã nhận được đáp ứng, ký hiệu là *.con*, ví dụ *connect.con*

Dựa trên quan hệ giữa bên cung cấp dịch vụ và bên yêu cầu dịch vụ cũng có thể phân biệt giữa loại dịch vụ có xác nhận và dịch vụ không xác nhận. Dịch có xác nhận đòi hỏi sử dụng cả bốn nguyên hàm, trong khi dịch vụ không xác nhận bỏ qua đáp ứng và xác nhận. Biểu đồ tuần tự trên *Hình 2.14* minh họa hai ví dụ tiêu biểu cho hai trường hợp này là dịch vụ tạo nối (*connect*) và ngắt nối (*disconnect*).

<!-- PAGE pdf=50 book=35 -->
> **[HÌNH VẼ - Hình 2.14: Dịch vụ có xác nhận và dịch vụ không xác nhận]**
> - **Loại hình:** Biểu đồ tuần tự (sequence diagram), gồm hai hình con a) và b).
> - **Các thành phần & nhãn chữ trong hình:**
>   - a) "Dịch vụ có xác nhận": hai đối tượng "Bên cầu" (bên yêu cầu dịch vụ, bên trái) và "Bên cung" (bên cung cấp dịch vụ, bên phải), mỗi bên có một đường thời gian nét đứt đi xuống. Bốn thông điệp theo thứ tự: "1: connect.req" (mũi tên từ Bên cầu sang Bên cung), "2: connect.ind" (mũi tên từ Bên cung về Bên cầu), "3: connect.res" (mũi tên từ Bên cung về Bên cầu), "4: connect.con" (mũi tên từ Bên cầu sang Bên cung).
>   - b) "Dịch vụ không xác nhận": "Bên cầu" và "Bên cung" với hai thông điệp: "1: disconnect.req" (mũi tên từ Bên cầu sang Bên cung), "2: diconnect.ind" (in trong hình như vậy; mũi tên từ Bên cung về Bên cầu).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Dịch vụ có xác nhận (ví dụ tạo nối – connect) sử dụng cả bốn nguyên hàm dịch vụ req, ind, res, con; dịch vụ không xác nhận (ví dụ ngắt nối – disconnect) chỉ dùng req và ind, bỏ qua đáp ứng (res) và xác nhận (con).

### 2.4.2 Giao thức

Bất cứ sự giao tiếp nào cũng cần một ngôn ngữ chung cho các đối tác. Trong kỹ thuật truyền thông, bên cung cấp dịch vụ cũng như bên sử dụng dịch vụ đều phải tuân thủ theo các qui tắc, thủ tục cho việc giao tiếp, gọi là *giao thức*. Giao thức chính là cơ sở cho việc thực hiện và sử dụng các dịch vụ truyền thông.

Một qui chuẩn giao thức bao gồm các thành phần sau:

- Cú pháp (*syntax*): Qui định về cấu trúc bức điện, gói dữ liệu dùng khi trao đổi, trong đó có phần thông tin hữu ích (dữ liệu) và các thông tin bổ trợ như địa chỉ, thông tin điều khiển, thông tin kiểm lỗi,...
- Ngữ nghĩa (*semantic*): Qui định ý nghĩa cụ thể của từng phần trong một bức điện, như phương pháp định địa chỉ, phương pháp bảo toàn dữ liệu, thủ tục điều khiển dòng thông tin, xử lý lỗi,...
- Định thời (*timing*): Qui định về trình tự, thủ tục giao tiếp, chế độ truyền (đồng bộ hay không đồng bộ), tốc độ truyền thông,...

Việc thực hiện một dịch vụ truyền thông trên cơ sở các giao thức tương ứng được gọi là *xử lý giao thức* Nói một cách khác, quá trình xử lý giao thức có thể là mã hóa (xử lý giao thức bên gửi) và giải mã (xử lý giao thức bên nhận). Tương tự như các dịch vụ truyền thông, có thể phân biệt các giao thức cấp thấp và giao thức cao cấp. Các giao thức cao cấp là cơ sở cho các dịch vụ cao cấp và các giao thức cấp thấp là cơ sở cho các dịch vụ cấp thấp.

<!-- PAGE pdf=51 book=36 -->
Giao thức cao cấp gần với người sử dụng, thường được thực hiện bằng phần mềm. Một số ví dụ về giao thức cao cấp là FTP (*File Transfer Protocol*) dùng trong trao đổi file từ xa, HTTP (*Hypertext Transfer Protocol*) dùng để trao đổi các trang HTML trong các ứng dụng Web, MMS (*Manufacturing Message Specification*) dùng trong tự động hóa công nghiệp.

Giao thức cấp thấp gần với phần cứng, thường được thực hiện trực tiếp bởi các mạch điện tử. Một số ví dụ giao thức cấp thấp quen thuộc là TCP/IP (*Transmission Control Protocol/Internet Protocol*) được dùng phổ biến trong Internet, HART (*Highway Adressable Remote Transducer*) dùng trong điều khiển quá trình, HDLC (*High Level Data-link Control*) làm cơ sở cho nhiều giao thức khác và UART dùng trong đa số các giao diện vật lý của các hệ thống bus trường. Hai giao thức nói sau - HDLC và UART - có vai trò quan trọng trong truyền thông công nghiệp và vì vậy được giới thiệu sơ lược dưới đây.

#### Giao thức HDLC

HDLC cho phép chế độ truyền bit nối tiếp đồng bộ hoặc không đồng bộ. Một bức điện, hay còn gọi là *khung* (*frame*) có cấu trúc như sau:

> **[HÌNH VẼ - Cấu trúc khung (frame) HDLC (hình không đánh số)]**
> - **Loại hình:** Khung bức điện.
> - **Các thành phần & nhãn chữ trong hình (từ trái sang phải, kích thước ghi phía trên mỗi ô):**
>   1. Cờ – 01111110
>   2. Địa chỉ – 8/16 bit
>   3. Điều khiển – 8 bit
>   4. Dữ liệu – n bit
>   5. FCS – 16/32 bit
>   6. Cờ – 01111110
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Khung bắt đầu và kết thúc bằng cờ hiệu (flag) 01111110; tiếp sau cờ đầu là ô địa chỉ (8 hoặc 16 bit), ô điều khiển (8 bit), phần dữ liệu (n bit), ô FCS (mã kiểm lỗi, 16 hoặc 32 bit), rồi cờ kết thúc.

| Cờ | Địa chỉ | Điều khiển | Dữ liệu | FCS | Cờ |
|---|---|---|---|---|---|
| 01111110 | 8/16 bit | 8 bit | n bit | 16/32 bit | 01111110 |

Mỗi khung được khởi đầu và kết thúc bằng một cờ hiệu (*flag*) với dãy bit 01111110. Dãy bit này được đảm bảo không bao giờ xuất hiện trong các phần thông tin khác qua phương pháp nhồi bit (*bit stuffing*), tức cứ sau một dãy 5 bit có giá trị 1 (11111) thì một bit 0 lại được bổ sung vào (chi tiết xem phần *Bảo toàn dữ liệu*). Ô địa chỉ tiếp theo chứa địa chỉ bên gửi và bên nhận. Tùy theo cách gán địa chỉ 4 hoặc 8 bit (tương ứng với 32 hoặc 256 địa chỉ khác nhau), ô này có chiều dài là 8 hoặc 16 bit.

Trong HDLC có ba loại bức điện, được phân biệt qua ô thông tin điều khiển (8 bit), đó là:

- *Information Frames*: Khung thông tin (I-Format)
- *Supervisory Frames*: Khung giám sát vận chuyển dữ liệu (S-Format)
- *Unnumbered Frames*: Khung bổ trợ kiểm soát các mối liên kết giữa các trạm (U-Format).

<!-- PAGE pdf=52 book=37 -->
Cấu trúc của ô thông tin điều khiển được qui định như sau:

> **[HÌNH VẼ - Cấu trúc ô thông tin điều khiển (8 bit) của khung HDLC (hình không đánh số)]**
> - **Loại hình:** Khung bức điện (sơ đồ phân bố bit của ô điều khiển).
> - **Các thành phần & nhãn chữ trong hình:** Các vị trí bit 1, 2, 3, 4, 5, 6, 7, 8 (ghi phía trên); ba hàng I-Format, S-Format, U-Format; các trường N(S), N(R), P/F, S, M.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:**
>   - I-Format: bit 1 = 0; bit 2–4 = N(S); bit 5 = P/F; bit 6–8 = N(R).
>   - S-Format: bit 1 = 1; bit 2 = 0; bit 3–4 = S; bit 5 = P/F; bit 6–8 = N(R).
>   - U-Format: bit 1 = 1; bit 2 = 1; bit 3–4 = M; bit 5 = P/F; bit 6–8 = M.
>   - Loại khung được phân biệt bởi bit 1 và bit 2 (0x = I-Format, 10 = S-Format, 11 = U-Format).

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| I-Format | 0 | N(S) | N(S) | N(S) | P/F | N(R) | N(R) | N(R) |
| S-Format | 1 | 0 | S | S | P/F | N(R) | N(R) | N(R) |
| U-Format | 1 | 1 | M | M | P/F | M | M | M |

- N(S): Số thứ tự khung đã được gửi chia modulo cho 8
- N(R): Số thứ tự khung chờ nhận được chia modulo cho 8
- P/F: Bit chỉ định kết thúc quá trình truyền
- S,M: Các bit có chức năng khác.

Ô thông tin có độ dài biến thiên, cũng có thể để trống nếu như bức điện không dùng vào mục đích vận chuyển dữ liệu. Sau ô thông tin là đến dãy bit kiểm lỗi (*FCS = Frame Check Sequence*), dùng vào mục đích bảo toàn dữ liệu. Tốc độ truyền thông tiêu biểu đối với HDLC từ 9,6 kbit/s đến 2 Mbit/s.

#### Giao thức UART

UART (*Universal Asynchronous Receiver/Transmitter*) là một mạch vi điện tử được sử dụng rất rộng rãi cho việc truyền bit nối tiếp cũng như chuyển đổi song song/nối tiếp giữa đường truyền và bus máy tính (xem mục Chế độ truyền tải). UART cho phép lựa chọn giữa chế độ truyền một chiều, hai chiều đồng bộ hoặc hai chiều không đồng bộ. Việc truyền tải được thực hiện theo từng ký tự 7 hoặc 8 bit, được bổ sung 2 bit đánh dấu đầu cuối và một bit kiểm tra lỗi chẵn lẽ (*parity bit*). Ví dụ với ký tự 8 bit được minh họa dưới đây.

> **[HÌNH VẼ - Khung ký tự UART 8 bit (hình không đánh số)]**
> - **Loại hình:** Khung bức điện (khung ký tự UART).
> - **Các thành phần & nhãn chữ trong hình (từ trái sang phải):** Start, 0, 1, 2, 3, 4, 5, 6, 7, P, Stop. Phía dưới: dưới "Start" ghi "0"; dưới bit "0" ghi "LSB"; dưới bit "7" ghi "MSB"; dưới "Stop" ghi "1".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Tổng cộng 11 bit: 1 bit khởi đầu (Start, luôn = 0), 8 bit dữ liệu truyền từ bit thấp LSB (bit 0) tới bit cao MSB (bit 7), 1 bit chẵn lẻ P (parity), 1 bit kết thúc (Stop, luôn = 1).

| Start | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | P | Stop |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | LSB | | | | | | | MSB | | 1 |

Bit khởi đầu (*Start bit*) bao giờ cũng là 0 và bit kết thúc (*Stop bit*) bao giờ cũng là 1. Các bit trong một ký tự được truyền theo thứ tự từ bit thấp (LSB) tới bit cao (MSB). Giá trị của bit chẵn lẻ P phụ thuộc vào cách chọn:

- Nếu chọn parity chẵn, thì P bằng 0 khi tổng số bit 1 là chẵn.
- Nếu chọn parity lẻ, thì P bằng 0 khi tổng số bit 1 là lẻ.

Như tên của nó đã thể hiện, chế độ truyền không đồng bộ được sử dụng ở đây, tức không có một tín hiệu riêng phục vụ cho việc đồng bộ hóa giữa bên gửi và bên nhận. Dựa vào các bit đầu cuối và tốc độ truyền thông đã được đặt trước cho cả hai bên, bên nhận thông tin phải tự chỉnh nhịp lấy mẫu của mình để đồng bộ với bên gửi.

<!-- PAGE pdf=53 book=38 -->
### 2.4.3 Mô hình lớp

Để trao đổi dữ liệu giữa hai thiết bị, các thủ tục, giao thức cần thiết có thể tương đối phức tạp. Rõ ràng điều cần ở đây là sự cộng tác của hai đối tác truyền thông trên một mức trừu tượng cao. Thay vì phải thực hiện tất cả các bước cần thiết trong một module duy nhất, có thể chia nhỏ thành các phần việc có thể thực hiện độc lập. Trong mô hình lớp, các phần việc được sắp xếp theo chiều dọc thành từng lớp, tương ứng với các lớp dịch vụ và các lớp giao thức khác nhau. Mỗi lớp giải quyết một nhiệm vụ rõ ràng phục vụ việc truyền thông. Một dịch vụ ở lớp trên sử dụng dịch vụ của lớp dưới ngay kề nó.

Để thực hiện một dịch vụ truyền thông, mỗi bức điện được xử lý qua nhiều lớp trên cơ sở các giao thức qui định, gọi là xử lý giao thức theo mô hình lớp. Mỗi lớp ở đây có thể thuộc chức năng của phần cứng hoặc phần mềm. Càng ở lớp cao hơn thì phần mềm càng chiếm vai trò quan trọng, trong khi việc xử lý giao thức ở các lớp dưới thường được các vi mạch điện tử trực tiếp thực hiện.

*Hình 2.15* minh họa nguyên tắc xử lý giao thức theo mô hình lớp. Đứng từ bên gửi thông tin, qua mỗi lớp từ trên xuống dưới, một số thông tin bổ trợ lại được gắn thêm vào phần dữ liệu do lớp trên đưa xuống, gọi là đầu giao thức (*protocol header*). Bên cạnh đó, thông tin cần truyền đi có thể được chia thành nhiều bức điện có đánh số thứ tự, hoặc một bức điện có thể tổng hợp nhiều nguồn thông tin khác nhau. Người ta cũng dùng các khái niệm như "đóng gói dữ liệu" hoặc "tạo khung" để chỉ các thao tác này.

Một quá trình ngược lại sẽ diễn ra bên nhận thông tin. Các phần header sẽ được các lớp tương ứng đọc, phân tích và tách ra trước khi gửi tiếp lên lớp trên. Các bức điện mang một nguồn thông tin sẽ được tổng hợp lại, hoặc một bức điện mang nhiều nguồn thông tin khác nhau sẽ được phân chia tương ứng. Đến lớp trên cùng, thông tin nguồn được tái tạo.

Với mô hình phân lớp, ý nghĩa của giao thức một lần nữa thể hiện rõ. Đương nhiên, để thực hiện truyền thông cần có hai đối tác tham gia, vậy phải tồn tại cùng một tập hợp các hàm phân lớp cả trong hai thiết bị. Quan hệ giao tiếp ở đây chính là quan hệ giữa các lớp tương đương của hai trạm. Chỉ khi các đối tác truyền thông trong các lớp tương đương sử dụng chung một ngôn ngữ, tức chung một giao thức thì mới có thể trao đổi thông tin. Trong trường hợp khác, cần có một phần tử trung gian hiểu cả hai giao thức, gọi chung là bộ chuyển đổi, có thể là *bridge* hay *gateway* -

<!-- PAGE pdf=54 book=39 -->
tùy theo lớp giao thức đang quan tâm. Vấn đề mấu chốt ở đây để có thể thực hiện được việc chuyển đổi là sự thống nhất về dịch vụ truyền thông của các lớp tương đương trong hai hệ thống khác nhau. Nếu hai hệ thống lại qui định các chuẩn khác nhau về dịch vụ thì việc chuyển đổi rất bị hạn chế và nhiều khi hoàn toàn không có ý nghĩa. Ví dụ, một bên đòi hỏi cài đặt các dịch vụ cao cấp như cài đặt và kiểm soát chạy chương trình từ xa, trong khi bên đối tác chỉ cung cấp dịch vụ trao đổi dữ liệu thuần túy thì việc chuyển đổi ở đây không có vai trò gì cũng như không thể thực hiện được. Tuy nhiên, càng những dịch vụ ở cấp thấp càng dễ có cơ hội đưa ra một chuẩn thống nhất cho cả hai phía.

> **[HÌNH VẼ - Hình 2.15: Xử lý giao thức theo mô hình lớp]**
> - **Loại hình:** Sơ đồ khối – mô hình lớp (đóng gói dữ liệu qua các lớp).
> - **Các thành phần & nhãn chữ trong hình:** Ba lớp xếp từ trên xuống, ngăn cách bởi các đường ngang: "Lớp N + 1", "Lớp N", "Lớp N - 1". Các khối: "(N + 1) - PDU", "(N) - PCI", "(N) - SDU", "(N) - PDU", "(N - 1) - PCI", "(N-1) - SDU", và một khối cuối cùng (không nhãn) chia làm hai phần. Chú giải:
>   - PDU: Protocol Data Unit - Khối dữ liệu giao thức
>   - SDU: Service Data Unit - Khối dữ liệu dịch vụ
>   - PCI: Protocol Control Information - Thông tin điều khiển giao thức
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** (N + 1) - PDU của lớp N + 1 được chuyển xuống (mũi tên đi xuống) thành (N) - SDU của lớp N; tại lớp N, (N) - PCI (phần đầu giao thức/header) được ghép vào phía trước (N) - SDU để tạo thành (N) - PDU (khối có hai phần: phần trái là PCI, phần phải là SDU). (N) - PDU tiếp tục được chuyển xuống thành (N-1) - SDU của lớp N - 1; tại đó (N - 1) - PCI được ghép vào phía trước để tạo khối dữ liệu của lớp N - 1. Như vậy, bên gửi đi từ trên xuống dưới, mỗi lớp gắn thêm header (PCI) vào dữ liệu do lớp trên đưa xuống (đóng gói dữ liệu).

### 2.4.4 Kiến trúc giao thức OSI

Trên thực tế, khó có thể xây dựng được một mô hình chi tiết thống nhất về chuẩn giao thức và dịch vụ cho tất cả các hệ thống truyền thông, nhất là khi các hệ thống rất đa dạng và tồn tại độc lập. Chính vì vậy, năm 1983 tổ chức chuẩn hoá quốc tế ISO đã đưa ra chuẩn ISO 7498 với *mô hình qui chiếu OSI* (*Open System Interconnection - Reference Model*), nhằm hỗ trợ xây dựng các hệ thống truyền thông có khả năng tương tác.

Lưu ý rằng, ISO/OSI hoàn toàn không phải là một chuẩn thống nhất về giao thức, cũng không phải là một chuẩn chi tiết về dịch vụ truyền thông.

<!-- PAGE pdf=55 book=40 -->
Có thể thấy, chuẩn này không đưa ra bất kỳ một qui định nào về cấu trúc một bức điện, cũng như không định nghĩa bất cứ một chuẩn dịch vụ cụ thể nào. OSI chỉ là một mô hình kiến trúc phân lớp với mục đích phục vụ việc sắp xếp và đối chiếu các hệ thống truyền thông có sẵn, trong đó có cả việc so sánh, đối chiếu các giao thức và dịch vụ truyền thông, cũng như cơ sở cho việc phát triển các hệ thống mới.

Theo mô hình OSI, chức năng hay dịch vụ của một hệ thống truyền thông được chia thành bảy lớp, tương ứng với mỗi lớp dịch vụ là một lớp giao thức. Các lớp này có thể do phần cứng hoặc phần mềm thực hiện, tuy nhiên chuẩn này không đề cập tới chi tiết một đối tác truyền thông phải thực hiện từng lớp đó như thế nào. Một lớp trên thực hiện dịch vụ của mình trên cơ sở sử dụng các dịch vụ ở một lớp phía dưới và theo đúng giao thức qui định tương ứng. Thông thường, các dịch vụ cấp thấp do phần cứng (các vi mạch điện tử) thực hiện, trong khi các dịch vụ cao cấp do phần mềm (hệ điều hành, phần mềm điều khiển, phần mềm ứng dụng) đảm nhiệm.

Việc phân lớp không những có ý nghĩa trong việc mô tả, đối chiếu các hệ thống truyền thông, mà còn giúp ích cho việc thiết kế các thành phần giao diện mạng. Một lớp bất kỳ trong bảy lớp có thể thay đổi trong cách thực hiện mà không ảnh hưởng tới các lớp khác, chừng nào nó giữ nguyên giao diện với lớp trên và lớp dưới nó. Vì đây là một mô hình qui chiếu có tính chất dùng để tham khảo, không phải hệ thống truyền thông nào cũng thực hiện đầy đủ cả bảy lớp đó. Ví dụ, vì lý do hiệu suất trao đổi thông tin và giá thành thực hiện, đối với các hệ thống bus trường thông thường chỉ thực hiện các lớp 1, 2 và 7. Trong các trường hợp này, có thể một số lớp không thực sự cần thiết hoặc chức năng của chúng được ghép với một lớp khác (ví dụ với lớp ứng dụng).

Một mô hình qui chiếu tạo ra cơ sở, nhưng không đảm bảo khả năng tương tác giữa các hệ thống truyền thông, các thiết bị truyền thông khác nhau. Với việc định nghĩa bảy lớp, OSI đưa ra một mô hình trừu tượng cho các quá trình giao tiếp phân cấp. Nếu hai hệ thống thực hiện cùng các dịch vụ và trên cơ sở một giao thức giống nhau ở một lớp, thì có nghĩa là hai hệ thống có khả năng tương tác ở lớp đó. Mô hình OSI có thể coi như một công trình khung, hỗ trợ việc phát triển và đặc tả các chuẩn giao thức.

Các lớp trong mô hình qui chiếu OSI và quan hệ giữa chúng với nhau được minh họa trên *Hình 2.16*. Tương ứng với mỗi lớp là một (nhóm) chức năng đặc trưng cho các dịch vụ và giao thức.

<!-- PAGE pdf=56 book=41 -->
> **[HÌNH VẼ - Hình 2.16: Mô hình qui chiếu ISO/OSI]**
> - **Loại hình:** Mô hình lớp OSI (sơ đồ khối hai trạm Bên gửi – Bên nhận).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Hai cột: "Bên gửi" (trái) và "Bên nhận" (phải); trên cùng mỗi cột là khối "Chương trình ứng dụng" (vẽ chồng nhiều lớp, biểu thị nhiều chương trình).
>   - Bảy lớp đánh số từ trên xuống, tên tiếng Anh và tiếng Việt ghi bên trái:
>     - 7 – Application – Lớp ứng dụng
>     - 6 – Presentation – Lớp biểu diễn dữ liệu
>     - 5 – Session – Lớp kiểm soát nối
>     - 4 – Transport – Lớp vận chuyển
>     - 3 – Network – Lớp mạng
>     - 2 – Data Link – Lớp liên kết dữ liệu
>     - 1 – Physical – Lớp vật lý
>   - Dưới cùng: khối "Môi trường truyền thông" (tô xám).
>   - Chú giải: mũi tên nét liền "Đường đi của dữ liệu"; mũi tên hai chiều nét gạch "Quan hệ giao tiếp logic giữa các lớp".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Ở Bên gửi, dữ liệu đi (mũi tên nét liền) từ Chương trình ứng dụng xuống lần lượt lớp 7 → 6 → 5 → 4 → 3 → 2 → 1, rồi xuống Môi trường truyền thông, đi ngang sang phía Bên nhận, sau đó đi lên lần lượt lớp 1 → 2 → 3 → 4 → 5 → 6 → 7 tới Chương trình ứng dụng của Bên nhận. Giữa các lớp tương đương của hai bên (7–7, 6–6, …, 1–1) và giữa hai Chương trình ứng dụng có mũi tên hai chiều nét gạch, biểu thị quan hệ giao tiếp logic giữa các đối tác thuộc các lớp tương ứng. Môi trường truyền thông và chương trình ứng dụng nằm ngoài phạm vi chuẩn OSI.

Cần phải nhấn mạnh rằng, bản thân môi trường truyền thông và các chương trình ứng dụng không thuộc phạm vi đề cập của chuẩn OSI. Như vậy, các lớp ở đây chính là các lớp chức năng trong các thành phần giao diện mạng của một trạm thiết bị, bao gồm cả phần cứng ghép nối và phần mềm cơ sở. Các mũi tên nét gạch chấm biểu thị quan hệ logic giữa các đối tác thuộc các lớp tương ứng, trong khi các mũi tên nét liền chỉ đường đi thực của dữ liệu.

Chức năng của các lớp được mô tả sơ lược dưới đây. Lưu ý, ở đây tên lớp năm (*Session*) được dịch sang "Kiểm soát nối" mặc dù không hoàn toàn chính xác về mặt từ ngữ, nhưng thể hiện rõ hơn về ý nghĩa của lớp này. Cách dịch theo nghĩa mà không theo từ này cũng phổ biến trong giới

<!-- PAGE pdf=57 book=42 -->
chuyên môn ở các nước trong khu vực không nói tiếng Anh². Trong một số tài liệu tiếng Việt, các tác giả chọn từ "Phiên" bởi nó ngắn gọn và sát với từ nguyên bản tiếng Anh.

#### Lớp ứng dụng (application layer)

Lớp ứng dụng là lớp trên cùng trong mô hình OSI, có chức năng cung cấp các dịch vụ cao cấp (trên cơ sở các giao thức cao cấp) cho người sử dụng và các chương trình ứng dụng. Ví dụ, có thể sắp xếp các dịch vụ và giao thức theo chuẩn MMS cũng như các dẫn xuất của nó sử dụng trong một số hệ thống bus trường thuộc lớp ứng dụng.

Các dịch vụ thuộc lớp ứng dụng hầu hết được thực hiện bằng phần mềm. Thành phần phần mềm này có thể được nhúng sẵn trong các linh kiện giao diện mạng, hoặc dưới dạng phần mềm điều khiển (drivers) có thể nạp lên khi cần thiết, và/hoặc một thư viện cho ngôn ngữ lập trình chuyên dụng hoặc ngôn ngữ lập trình phổ thông. Để có khả năng sử dụng dễ dàng trong một chương trình ứng dụng (ví dụ điều khiển cơ sở hoặc điều khiển giám sát), nhiều hệ thống cung cấp các dịch vụ này thông qua các khối chức năng (*function block*). Đối với các thiết bị trường thông minh, các khối chức năng này không chỉ đơn thuần mang tính chất của dịch vụ truyền thông, mà còn tích hợp cả một số chức năng xử lý thông tin, thậm chí cả điều khiển tại chỗ. Đây cũng chính là xu hướng mới trong việc chuẩn hóa lớp ứng dụng cho các hệ thống bus trường, hướng tới kiến trúc điều khiển phân tán triệt để.

#### Lớp biểu diễn dữ liệu (presentation layer)

Trong một mạng truyền thông, ví dụ mạng máy tính, các trạm máy tính có thể có kiến trúc rất khác nhau, sử dụng các hệ điều hành khác nhau và vì vậy cách biểu diễn dữ liệu của chúng cũng có thể rất khác nhau. Sự khác nhau trong cách biểu diễn dữ liệu có thể là độ dài khác nhau cho một kiểu dữ liệu, hoặc cách sắp xếp các byte khác nhau trong một kiểu nhiều byte, hoặc sử dụng bảng mã ký tự khác nhau. Ví dụ, một số nguyên có kiểu integer có thể biểu diễn bằng 2 byte, 4 byte hoặc 8 byte, tùy theo thế hệ CPU, hệ điều hành và mô hình lập trình. Ngay cả một kiểu integer có chiều dài 2 byte cũng có hai cách sắp xếp thứ tự byte giá trị cao đứng trước hay đứng sau byte giá trị thấp. Một ví dụ khác là sự khác nhau trong

---

² Ví dụ, một số tài liệu tiếng Đức sử dụng từ "Verbindungsschicht", tức "Lớp nối", mặc dù hoàn toàn có thể dịch từ-sang-từ là "Sitzungsschicht".

<!-- PAGE pdf=58 book=43 -->
cách sử dụng bảng mã ký tự trong các hệ thống vận chuyển thư điện tử, gây ra không ít rắc rối cho người sử dụng thuộc các nước không nói tiếng Anh. Trong khi đa số các hệ thống mới sử dụng 8 bit, thì một số hệ thống cũ chỉ xử lý được ký tự 7 bit, vì vậy một số ký tự được mã hóa với giá trị lớn hơn 127 bị hiểu sai.

Chức năng của lớp biểu diễn dữ liệu là chuyển đổi các dạng biểu diễn dữ liệu khác nhau về cú pháp thành một dạng chuẩn, nhằm tạo điều kiện cho các đối tác truyền thông có thể hiểu được nhau mặc dù chúng sử dụng các kiểu dữ liệu khác nhau. Nói một cách khác, lớp biểu diễn dữ liệu giải phóng sự phụ thuộc của lớp ứng dụng vào các phương pháp biểu diễn dữ liệu khác nhau. Ngoài ra, lớp này còn có thể cung cấp một số dịch vụ bảo mật dữ liệu, ví dụ qua phương pháp sử dụng mã khóa.

Nếu như cách biểu diễn dữ liệu được thống nhất, chuẩn hóa, thì chức năng này không nhất thiết phải tách riêng thành một lớp độc lập, mà có thể kết hợp thực hiện trên lớp ứng dụng để đơn giản hóa và nâng cao hiệu suất của việc xử lý giao thức. Đây chính là một đặc trưng trong các hệ thống bus trường.

#### Lớp kiểm soát nối (session layer)

Một quá trình truyền thông, ví dụ trao đổi dữ liệu giữa hai chương trình ứng dụng thuộc hai nút mạng, thường được tiến hành thành nhiều giai đoạn. Cũng như việc giao tiếp giữa hai người cần có việc tổ chức mối quan hệ, giữa hai đối tác truyền thông cần có sự hỗ trợ tổ chức mối liên kết. Lớp kiểm soát nối có chức năng kiểm soát mối liên kết truyền thông giữa các chương trình ứng dụng, bao gồm các việc tạo lập, quản lý và kết thúc các đường nối giữa các ứng dụng đối tác. Cần phải nhắc lại rằng, mối liên kết giữa các chương trình ứng dụng mang tính chất logic; thông qua một mối liên kết vật lý (giữa hai trạm, giữa hai nút mạng) có thể tồn tại song song nhiều đường nối logic. Thông thường, kiểm soát nối thuộc chức năng của hệ điều hành. Để thực hiện các đường nối giữa hai ứng dụng đối tác, hệ điều hành có thể tạo các quá trình tính toán song song (cạnh tranh). Như vậy, nhiệm vụ đồng bộ hóa các quá trình tính toán này đối với việc sử dụng chung một giao diện mạng cũng thuộc chức năng của lớp kiểm soát nối. Chính vì thế, lớp này còn có tên là *lớp đồng bộ hóa*.

Trong các hệ thống bus trường, quan hệ nối giữa các chương trình ứng dụng được xác định sẵn (quan hệ tĩnh) nên lớp kiểm soát nối không đóng vai trò gì đáng kể. Đối với một số hệ thống khác, chức năng của lớp này

<!-- PAGE pdf=59 book=44 -->
được đẩy lên kết hợp với lớp ứng dụng vì lý do hiệu suất xử lý truyền thông.

#### Lớp vận chuyển (transport layer)

Bất kể bản chất của các ứng dụng cần trao đổi dữ liệu, điều cần thiết là dữ liệu phải được trao đổi một cách tin cậy. Khi một khối dữ liệu được chuyển đi thành từng gói, cần phải đảm bảo tất cả các gói đều đến đích và theo đúng trình tự chúng được chuyển đi. Chức năng của lớp vận chuyển là cung cấp các dịch vụ cho việc thực hiện vận chuyển dữ liệu giữa các chương trình ứng dụng một cách tin cậy, bao gồm cả trách nhiệm khắc phục lỗi và điều khiển lưu thông. Nhờ vậy mà các lớp trên có thể thực hiện được các chức năng cao cấp mà không cần quan tâm tới cơ chế vận chuyển dữ liệu cụ thể.

Các nhiệm vụ cụ thể của lớp vận chuyển bao gồm:

- Quản lý về tên hình thức cho các trạm sử dụng
- Định vị các đối tác truyền thông qua tên hình thức và/hoặc địa chỉ
- Xử lý lỗi và kiểm soát dòng thông tin, trong đó có cả việc lập lại quan hệ liên kết và thực hiện các thủ tục gửi lại dữ liệu khi cần thiết
- Dồn kênh các nguồn dữ liệu khác nhau
- Đồng bộ hóa giữa các trạm đối tác.

Để thực hiện việc vận chuyển một cách hiệu quả, tin cậy, một dữ liệu cần chuyển đi có thể được chia thành nhiều đơn vị vận chuyển (*data segment unit*) có đánh số thứ tự kiểm soát trước khi bổ sung các thông tin kiểm soát lưu thông.

Do các đặc điểm riêng của mạng truyền thông công nghiệp, một số nhiệm vụ cụ thể của lớp vận chuyển trở nên không cần thiết, ví dụ việc dồn kênh hoặc kiểm soát lưu thông. Một số chức năng còn lại được dồn lên kết hợp với lớp ứng dụng để tiện việc thực hiện và tạo điều kiện cho người sử dụng tự chọn phương án tối ưu hóa và nâng cao hiệu suất truyền thông.

#### Lớp mạng (network layer)

Một hệ thống mạng diện rộng (ví dụ Internet hay mạng viễn thông) là sự liên kết của nhiều mạng tồn tại độc lập. Mỗi mạng này đều có một không gian địa chỉ và có một cách đánh địa chỉ riêng biệt, sử dụng công nghệ truyền thông khác nhau. Một bức điện đi từ đối tác A sang một đối tác B ở

<!-- PAGE pdf=60 book=45 -->
một mạng khác có thể qua nhiều đường khác nhau, thời gian, quãng đường vận chuyển và chất lượng đường truyền vì thế cũng khác nhau. Lớp mạng có trách nhiệm tìm đường đi tối ưu (*routing*) cho việc vận chuyển dữ liệu, giải phóng sự phụ thuộc của các lớp bên trên vào phương thức chuyển giao dữ liệu và công nghệ chuyển mạch dùng để kết nối các hệ thống khác nhau. Tiêu chuẩn tối ưu ở đây hoàn toàn dựa trên yêu cầu của các đối tác, ví dụ yêu cầu về thời gian, quãng đường, về giá thành dịch vụ hay yêu cầu về chất lượng dịch vụ. Việc xây dựng và hủy bỏ các quan hệ liên kết giữa các nút mạng cũng thuộc trách nhiệm của lớp mạng.

Có thể nhận thấy, lớp mạng không có ý nghĩa đối với một hệ thống truyền thông công nghiệp, bởi ở đây hoặc không có nhu cầu trao đổi dữ liệu giữa hai trạm thuộc hai mạng khác nhau, hoặc việc trao đổi được thực hiện gián tiếp thông qua chương trình ứng dụng (không thuộc lớp nào trong mô hình OSI). Việc thực hiện trao đổi dữ liệu thông qua chương trình ứng dụng xuất phát từ lý do là người sử dụng (lập trình) muốn có sự kiểm soát trực tiếp tới đường đi của một bức điện để đảm bảo tính năng thời gian thực, chứ không muốn phụ thuộc vào thuật toán tìm đường đi tối ưu của các bộ router. Cũng vì vậy, các bộ router thông dụng trong liên kết mạng hoàn toàn không có vai trò gì trong các hệ thống bus trường.

#### Lớp liên kết dữ liệu (data link layer)

Lớp liên kết dữ liệu có trách nhiệm truyền dẫn dữ liệu một cách tin cậy trong qua mối liên kết vật lý, trong đó bao gồm việc điều khiển việc truy nhập môi trường truyền dẫn và bảo toàn dữ liệu. Lớp liên kết dữ liệu cũng thường được chia thành hai lớp con tương ứng với hai chức năng nói trên: Lớp điều khiển truy nhập môi trường (*medium access control*, MAC) và lớp điều khiển liên kết logic (*logical link control*, LLC). Trong một số hệ thống, lớp liên kết dữ liệu có thể đảm nhiệm thêm các chức năng khác như kiểm soát lưu thông và đồng bộ hóa việc chuyển giao các khung dữ liệu.

Để thực hiện chức năng bảo toàn dữ liệu, thông tin nhận được từ lớp phía trên được đóng gói thành các bức điện có chiều dài hợp lý (*frame*). Các khung dữ liệu này chứa các thông tin bổ sung phục vụ mục đích kiểm lỗi, kiểm soát lưu thông và đồng bộ hóa. Lớp liên kết dữ liệu bên phía nhận thông tin sẽ dựa vào các thông tin này để xác định tính chính xác của dữ liệu, sắp xếp các khung lại theo đúng trình tự và khôi phục lại thông tin để chuyển tiếp lên lớp trên nó.

<!-- PAGE pdf=61 book=46 -->
#### Lớp vật lý (physical layer)

Lớp vật lý là lớp dưới cùng trong mô hình phân lớp chức năng truyền thông của một trạm thiết bị. Lớp này đảm nhiệm toàn bộ công việc truyền dẫn dữ liệu bằng phương tiện vật lý. Các qui định ở đây mô tả giao diện vật lý giữa một trạm thiết bị và môi trường truyền thông:

- Các chi tiết về cấu trúc mạng (bus, cây, hình sao,...)
- Kỹ thuật truyền dẫn (RS-485, MBP, truyền cáp quang,...)
- Phương pháp mã hóa bit (NRZ, Manchester, FSK,...)
- Chế độ truyền tải (dải rộng/dải cơ sở/dải mang, đồng bộ/không đồng bộ)
- Các tốc độ truyền cho phép
- Giao diện cơ học (phích cắm, giắc cắm,...).

Lưu ý rằng lớp vật lý hoàn toàn không đề cập tới môi trường truyền thông, mà chỉ nói tới giao diện với nó. Có thể nói, qui định về môi trường truyền thông nằm ngoài phạm vi của mô hình OSI.

Lớp vật lý cần được chuẩn hóa sao cho một hệ thống truyền thông có sự lựa chọn giữa một vài khả năng khác nhau. Trong các hệ thống bus trường, sự lựa chọn này không lớn quá, hầu hết dựa trên một vài chuẩn và kỹ thuật cơ bản.

Tiến trình thực hiện giao tiếp theo mô hình OSI được minh họa bằng một ví dụ trao đổi dữ liệu giữa một máy tính điều khiển và một thiết bị đo thông minh, như thể hiện trên *Hình 2.17*. Các mũi tên nét gạch chấm biểu thị quan hệ giao tiếp logic giữa các lớp tương đương thuộc hai trạm. Lớp vật lý thuộc trạm A được nối trực tiếp với lớp vật lý thuộc trạm B qua cáp truyền. Trong thực tế, các chức năng thuộc lớp vật lý và lớp liên kết dữ liệu được thực hiện hầu hết trên các mạch vi điện tử của phần giao diện mạng. Đối với máy tính điều khiển hoặc thiết bị đo thì phần giao diện mạng có thể tích hợp trong phần xử lý trung tâm, hoặc dưới dạng một module riêng.

Khi chương trình điều khiển ở trạm A cần cập nhật giá trị đo, nó sẽ sử dụng dịch vụ trao đổi dữ liệu ở lớp ứng dụng để gửi một yêu cầu tới trạm B. Trong thực tế, quá trình này có thể được thực hiện đơn giản bằng cách gọi một hàm trong thư viện giao tiếp của mạng được sử dụng. Quan hệ nối giữa hai trạm đã được thiết lập sẵn.

<!-- PAGE pdf=62 book=47 -->
> **[HÌNH VẼ - Hình 2.17: Ví dụ giao tiếp theo mô hình OSI]**
> - Các khối/nhãn chữ trong hình:
>   - Cột bên trái: **Máy tính điều khiển (Trạm A)** gồm các lớp xếp chồng từ trên xuống dưới: `CT điều khiển`, `Lớp ứng dụng`, `Lớp 3-6` (viền nét đứt), `Lớp liên kết dữ liệu`, `Lớp vật lý`.
>   - Cột bên phải: **Thiết bị đo (Trạm B)** gồm các lớp xếp chồng từ trên xuống dưới: `CT thu thập DL`, `Lớp ứng dụng`, `Lớp 3-6` (viền nét đứt), `Lớp liên kết dữ liệu`, `Lớp vật lý`.
>   - Đường truyền phía dưới nối giữa hai lớp vật lý có nhãn: `Cáp truyền`.
> - Cấu trúc/kết nối/ý nghĩa kỹ thuật: Minh họa quan hệ giao tiếp logic ngang hàng (biểu diễn bằng các mũi tên nét đứt hai chiều giữa `Lớp ứng dụng` — `Lớp ứng dụng`, `Lớp liên kết dữ liệu` — `Lớp liên kết dữ liệu`, và `Lớp vật lý` — `Lớp vật lý` của hai trạm) và kết nối vật lý trực tiếp qua cáp truyền ở dưới cùng nối hai lớp vật lý của Máy tính điều khiển (Trạm A) và Thiết bị đo (Trạm B).

Lớp ứng dụng bên A xử lý yêu cầu của chương trình điều khiển và chuyển tiếp mã lệnh xuống lớp phía dưới - lớp biểu diễn dữ liệu. Lớp này biểu diễn mã lệnh thành một dãy bit có độ dài và thứ tự qui ước, sau đó chuyển tiếp xuống lớp kiểm soát nối. Lớp kiểm soát nối sẽ bổ sung thông tin để phân biệt yêu cầu cập nhật dữ liệu xuất phát từ quan hệ nối logic nào, từ quá trình tính toán nào. Bước này trở nên cần thiết khi trong một chương trình ứng dụng có nhiều quá trình tính toán cạnh tranh (*task*) cần phải sử dụng dịch vụ trao đổi dữ liệu, và kết quả cập nhật dữ liệu phải được đưa trả về đúng nơi yêu cầu.

Khối dữ liệu giao thức (PDU) từ lớp kiểm soát nối chuyển xuống được lớp vận chuyển sắp xếp một kênh truyền tải và đảm bảo yêu cầu sẽ được chuyển tới bên B một cách tin cậy. Sử dụng dịch vụ chuyển mạch và tìm đường đi tối ưu của lớp mạng, một số thông tin sẽ được bổ sung vào bức điện cần truyền nếu cần thiết. Tiếp theo, lớp liên kết dữ liệu gắn thêm các thông tin bảo toàn dữ liệu, sử dụng thủ tục truy nhập môi trường để chuyển bức điện xuống lớp vật lý. Cuối cùng, các vi mạch điện tử dưới lớp vật lý (ví dụ các bộ thu phát RS-485) chuyển hóa dãy bit sang một dạng tín hiệu thích hợp với đường truyền (mã hóa bit) để gửi sang bên B, với một tốc độ truyền - hay nói cách khác là tốc độ mã hóa bit - theo qui ước.

Quá trình ngược lại diễn ra bên B. Qua lớp vật lý, tín hiệu nhận được được giải mã và dãy bit dữ liệu được khôi phục. Mỗi lớp phía trên sẽ phân tích phần thông tin bổ sung của mình để thực hiện các chức năng tương

<!-- PAGE pdf=63 book=48 -->
ứng. Trước khi chuyển lên lớp trên tiếp theo, phần thông tin này được tách ra. Đương nhiên, các quá trình này đòi hỏi hai lớp đối tác của hai bên phải hiểu được thông tin đó có cấu trúc và ý nghĩa như thế nào, tức là phải sử dụng cùng một giao thức. Cuối cùng, chương trình thu thập dữ liệu bên thiết bị đo nhận được yêu cầu và chuyển giá trị đo cập nhật trở lại trạm A cũng theo đúng trình tự như trên.

### 2.4.5 Kiến trúc giao thức TCP/IP

TCP/IP (*Transmission Control Protocol/Internet Protocol*) là kết quả nghiên cứu và phát triển giao thức trong mạng chuyển mạch gói thử nghiệm mang tên Arpanet do ARPA (*Advanced Research Projects Agency*) thuộc Bộ quốc phòng Hoa kỳ tài trợ. Khái niệm TCP/IP dùng để chỉ cả một tập giao thức và dịch vụ truyền thông được công nhận thành chuẩn cho Internet. Cho đến nay, TCP/IP đã xâm nhập tới rất nhiều phạm vi ứng dụng khác nhau; trong đó có các mạng máy tính cục bộ và mạng truyền thông công nghiệp.

Kiến trúc giao thức TCP/IP và đối chiếu với mô hình OSI được minh họa trên *Hình 2.18*. Khác với OSI, thực ra không có một mô hình giao thức nào được công bố chính thức cho TCP/IP. Tuy nhiên, dựa theo các chuẩn giao thức đã được phát triển, ta có thể sắp xếp các chức năng truyền thông cho TCP/IP thành năm lớp độc lập là lớp ứng dụng, lớp vận chuyển, lớp Internet, lớp truy nhập mạng và lớp vật lý.

Nếu tách riêng TCP và IP thì đó là những chuẩn riêng về giao thức truyền thông, tương đương với lớp vận chuyển và lớp mạng trong mô hình OSI. Nhưng người ta cũng dùng TCP/IP để chỉ một mô hình truyền thông, ra đời trước khi có chuẩn OSI.

#### Lớp ứng dụng

Lớp ứng dụng thực hiện các chức năng hỗ trợ cần thiết cho nhiều ứng dụng khác nhau. Với mỗi loại ứng dụng cần một module riêng biệt, ví dụ FTP (*File Transfer Protocol*) cho chuyển giao file, TELNET cho làm việc với trạm chủ từ xa, SMTP (*Simple Mail Transfer Protocol*) cho chuyển thư điện tử, SNMP (*Simple Network Management Protocol*) cho quản trị mạng và DNS (*Domain Name Service*) phục vụ quản lý và tra cứu danh sách tên và địa chỉ Internet.

<!-- PAGE pdf=64 book=49 -->
> **[HÌNH VẼ - Hình 2.18: So sánh TCP/IP với OSI]**
> - Các khối/nhãn chữ trong hình:
>   - Cột bên trái **OSI** (7 lớp từ trên xuống dưới): `Lớp ứng dụng`, `Lớp biểu diễn dữ liệu`, `Lớp kiểm soát nối`, `Lớp vận chuyển`, `Lớp mạng`, `Lớp liên kết dữ liệu`, `Lớp vật lý`.
>   - Cột bên phải **TCP/IP** (5 lớp từ trên xuống dưới):
>     - `Lớp ứng dụng` (chứa các giao thức: `TELNET`, `FTP`, `SNMP`, `SMTP`, `DNS`)
>     - `Lớp vận chuyển` (chứa các giao thức: `TCP`, `UDP`)
>     - `Lớp Internet` (chứa các giao thức: `ICMP`, `IP`, `ARP`, `RARP`)
>     - `Lớp truy nhập mạng`
>     - `Lớp vật lý`
> - Cấu trúc/kết nối/ý nghĩa kỹ thuật: Đối chiếu tương ứng giữa các lớp của mô hình 7 lớp OSI và kiến trúc 5 lớp TCP/IP: `Lớp ứng dụng` của TCP/IP tương đương với `Lớp ứng dụng`, `Lớp biểu diễn dữ liệu` và phần trên của `Lớp kiểm soát nối` trong OSI; `Lớp vận chuyển` của TCP/IP tương đương với phần dưới của `Lớp kiểm soát nối` và `Lớp vận chuyển` trong OSI; `Lớp Internet` tương đương với `Lớp mạng`; `Lớp truy nhập mạng` tương đương với `Lớp liên kết dữ liệu`; `Lớp vật lý` tương đương với `Lớp vật lý`.

#### Lớp vận chuyển

Cơ chế bảo đảm dữ liệu được vận chuyển một cách tin cậy hoàn toàn không phụ thuộc vào đặc tính của các ứng dụng sử dụng dữ liệu. Chính vì thế, cơ chế này được sắp xếp vào một lớp độc lập để tất cả các ứng dụng khác nhau có thể sử dụng chung, được gọi là lớp vận chuyển. Có thể nói, TCP là giao thức tiêu biểu nhất, phổ biến nhất phục vụ việc thực hiện chức năng nói trên. TCP hỗ trợ việc trao đổi dữ liệu trên cơ sở dịch vụ có nối.

Bên cạnh TCP, giao thức UDP (*User Data Protocol*) cũng được sử dụng cho lớp vận chuyển. Khác với TCP, UDP cung cấp dịch vụ không có nối cho việc gửi dữ liệu mà không đảm bảo tuyệt đối đến đích, không đảm bảo trình tự đến đích của các gói dữ liệu. Tuy nhiên, UDP lại đơn giản và hiệu suất, chỉ đòi hỏi một cơ chế xử lý giao thức tối thiểu, vì vậy thường được dùng làm cơ sở thực hiện các giao thức cao cấp theo yêu cầu riêng của người sử dụng; một ví dụ tiêu biểu là giao thức SNMP.

#### Lớp Internet

Tương tự như lớp mạng ở OSI, lớp Internet có chức năng chuyển giao dữ liệu giữa nhiều mạng được liên kết với nhau. Giao thức IP được sử

<!-- PAGE pdf=65 book=50 -->
dụng ở chính lớp này, như cái tên của nó hàm ý. Giao thức IP được thực hiện không những ở các thiết bị đầu cuối, mà còn ở các bộ router. Một router chính là một thiết bị xử lý giao thức dùng để liên kết hai mạng, có chức năng chuyển giao dữ liệu từ một mạng này sang một mạng khác, trong đó có cả nhiệm vụ tìm đường đi tối ưu.

#### Lớp truy nhập mạng

Lớp truy nhập mạng liên quan tới việc trao đổi dữ liệu giữa hai trạm thiết bị trong cùng một mạng. Các chức năng bao gồm việc kiểm soát truy nhập môi trường truyền dẫn, kiểm lỗi và lưu thông dữ liệu, giống như lớp liên kết dữ liệu trong mô hình OSI.

#### Lớp vật lý

Giống như trong mô hình OSI, lớp vật lý đề cập tới giao diện vật lý giữa một thiết bị truyền dữ liệu (ví dụ máy tính PC, PLC) với môi trường truyền dẫn hay mạng, trong đó có đặc tính tín hiệu, chế độ truyền, tốc độ truyền và cấu trúc cơ học các phích cắm/giắc cắm.

<!-- PAGE pdf=66 book=51 -->
ứng dụng trong nhiều hệ thống bus trường. Một số ví dụ như FMS (*Fieldbus Message Specification*) của PROFIBUS, PMS (*Peripheral Message Specification*) của INTERBUS, MPS (*Manufacturing Periodic/aperiodic Services*) của WorldFIP và RAC (*Remote Access Control*) của Bitbus đều là các tập con các dịch vụ MMS.

Các dịch vụ được định nghĩa trong MMS có tính chất thông dụng và đa dạng, có thể thích hợp với rất nhiều loại thiết bị, nhiều ứng dụng và ngành công nghiệp khác nhau. Ví dụ, dịch vụ *Read* cho phép một chương trình ứng dụng hoặc một thiết bị đọc một hoặc nhiều biến một lúc từ một chương trình ứng dụng hoặc một thiết bị khác. Bất kể một thiết bị là PLC hay robot, một chương trình điều khiển tự động hay chương trình điều khiển giám sát, các dịch vụ và thông báo MMS đều như nhau.

Về cơ bản, MMS định nghĩa:

- Hơn 80 dịch vụ truyền thông thông dụng cho các hệ thống bus, trong đó có kiểm soát đường nối, truy nhập biến, điều khiển sự kiện, cài đặt và can thiệp chương trình
- Một giao thức qui định cấu trúc dữ liệu cho việc chuyển giao tham số của các dịch vụ
- Mô hình một số đối tượng "ảo", đại diện cho các đối tượng vật lý (máy móc, robot,..)
- Một cơ chế Client/Server trong quan hệ giữa các đối tác truyền thông.

Chuẩn ISO/IEC 9506 bao gồm hai phần cốt lõi sau:

- Phần 1: Đặc tả dịch vụ, định nghĩa mô hình thiết bị sản xuất ảo VMD (*Virtual Manufacturing Device*), các dịch vụ trao đổi giữa các nút mạng, các thuộc tính cũng như tham số tương ứng với VMD và các dịch vụ.
- Phần 2: Đặc tả giao thức, định nghĩa trình tự các thông báo được gửi đi trong mạng, cấu trúc và kiểu mã hóa các thông báo, tương tác giữa MMS với các lớp khác trong mô hình OSI. MMS sử dụng chuẩn lớp biểu diễn dữ liệu ASN.1 (Abstract Notation Number One - ISO 8824) để đặc tả cấu trúc các thông báo.

Ngoài ra, bốn phần phụ tiếp theo - được gọi là các chuẩn đi kèm (*Companion Standard*) - mở rộng phần cốt lõi nhằm thích ứng cho các lĩnh vực ứng dụng điều khiển khác nhau như *Robot Control* (phần 3),

<!-- PAGE pdf=67 book=52 -->
*Numeric Control* (phần 4), *Programmable Controller* (phần 5) và *Process Control* (phần 6).

Một trong những điểm đặc trưng của MMS là mô hình đối tượng VMD. Trên quan điểm hướng đối tượng, mô hình VMD cho phép các thiết bị đóng vai trò một server, cung cấp các dịch vụ cho các client thông qua các đối tượng ảo. Các đối tượng ảo này đại diện cho những đối tượng khác nhau trong một hệ thống kỹ thuật, trong đó có cả các biến, chương trình, sự kiện, v.v... Mỗi chương trình ứng dụng có thể đồng thời đóng vai trò server và client. Mô hình VMD định nghĩa các đối tượng sau:

- *VMD*: Bản thân VMD được coi là một đối tượng hợp thành từ các đối tượng khác, đại diện cho toàn bộ một thiết bị.
- *Domain*: Đại diện một phần nhớ có liên kết trong một VMD, ví dụ phần nhớ cho một chương trình có thể nạp xuống (*download*) và nạp lên (*upload*) được.
- *Program Invocation*: Một chương trình chạy trong bộ nhớ chính được hợp thành bởi một hoặc nhiều *domain*.
- *Variable*: Một biến dữ liệu có kiểu (ví dụ số nguyên, số thực dấu phẩy động, mảng).
- *Kiểu*: Mô tả cấu trúc và ý nghĩa của dữ liệu chứa trong một biến.
- *Named Variable List*: Một danh sách nhiều biến có tên.
- *Semaphore*: Một đối tượng dùng để kiểm soát việc truy nhập cạnh tranh một tài nguyên chung (ví dụ bộ nhớ, CPU, cổng vào/ra)
- *Operator Station*: Một trạm có màn hình và bàn phím dùng cho thao tác viên vận hành quá trình.
- *Event Condition*: Một đối tượng đại diện cho trạng thái của một sự kiện
- *Event Action*: Một đối tượng đại diện hành động được thực hiện khi trạng thái của một sự kiện thay đổi
- *Event Enrollment*: Một đối tượng đại diện cho một chương trình ứng dụng mạng được thông báo khi khi trạng thái của một sự kiện thay đổi.
- *Journal*: Một đối tượng ghi lại diễn biến của các sự kiện và biến theo thời gian.
- *File*: Một file trong một trạm server.
- *Transaction*: Đại diện một yêu cầu dịch vụ MMS riêng biệt.

<!-- PAGE pdf=68 book=53 -->
Các loại dịch vụ tương ứng với các đối tượng cơ bản được giới thiệu tóm tắt trong bảng 2.1.

**Bảng 2.1: Tổng quan các dịch vụ MMS cơ bản**

| Nhóm dịch vụ | Mô tả tóm tắt các dịch vụ | Ví dụ |
|---|---|---|
| Environment and General Management Services | Khởi tạo/Kết thúc các quan hệ truyền thông | - Initiate<br>- Abort |
| VMD Support Services | Thông tin về trạng thái của một thiết bị ảo, về các đặc tính, thông số và đối tượng của nó | - Status<br>- UnsolicitedStatus<br>- Identity |
| Domain Management Services | Tạo lập, nạp lên/nạp xuống và xóa Domain | - InitiateDownloadSequence<br>- DownloadSegment<br>- InitiateUploadSequence<br>- UploadSegment<br>- RequestDomainDownload<br>- RequestDomainUpload |
| Program Invocation Management Services | Tạo lập, xóa và kiểm soát Program Invocation | - CreateProgramInvocation<br>- Start<br>- Stop<br>- Resume<br>- Reset |
| Variable Access Services | Truy nhập các biến của một VMD | - Read<br>- Write |
| Semaphore Management Services | Đồng bộ hóa việc truy nhập cạnh tranh tài nguyên của VMD | - DefineSemaphore<br>- DelelteSemaphore<br>- ReportSemaphoreStatus |
| Operator Communication Services | Hỗ trợ việc giao tiếp với một trạm thao tác | - Input<br>- Output |
| Event Management Services | Xử lý sự kiện, sự cố | - AlterEventCondition Monitoring<br>- EventNofification<br>- AcknowledgeEvent Notification |
| Journal Management Services | Ghi biên bản các sự kiện và thông tin | - InitiateJournal<br>- ReportJournalStatus |

<!-- PAGE pdf=69 book=54 -->
## 2.5 Truy nhập bus

### 2.5.1 Đặt vấn đề

Trong các hệ thống mạng truyền thông công nghiệp thì các hệ thống có cấu trúc dạng bus, hay các *hệ thống bus* đóng vai trò quan trọng nhất vì những lý do sau:

- Chi phí ít cho dây dẫn
- Dễ thực hiện lắp đặt
- Linh hoạt
- Thích hợp cho việc truyền dẫn trong phạm vi khoảng cách vừa và nhỏ.

Trong một mạng có cấu trúc bus, các thành viên phải chia nhau thời gian sử dụng đường dẫn. Để tránh sự xung đột về tín hiệu gây ra sai lệnh về thông tin, ở mỗi thời điểm trên một đường dẫn chỉ duy nhất một điện tín được phép truyền đi. Chính vì vậy mạng phải được điều khiển sao cho tại một thời điểm nhất định thì chỉ một thành viên trong mạng được gửi thông tin đi. Còn số lượng thành viên trong mạng muốn nhận thông tin thì không hạn chế. Một trong những vấn đề quan trọng hàng đầu ảnh hưởng tới chất lượng của mỗi hệ thống bus là phương pháp phân chia thời gian gửi thông tin trên đường dẫn hay phương pháp *truy nhập bus*.

Lưu ý rằng, ở một số cấu trúc khác không phải dạng bus, vấn đề xung đột tín hiệu cũng có thể xảy ra, tuy không hiển nhiên như ở cấu trúc bus. Ví dụ đối với cấu trúc mạch vòng, mỗi trạm không phải bao giờ cũng có khả năng khống chế hoàn toàn tín hiệu đi qua nó. Hay ở cấu trúc hình sao, có thể trạm trung tâm không có vai trò chủ động, mà chỉ là bộ chia tín hiệu nên khả năng gây xung đột không thể tránh khỏi. Trong các cấu trúc này ta vẫn cần một biện pháp phân chia quyền truy nhập, tuy có thể đơn giản hơn so với ở cấu trúc bus. Chính vì thế, khái niệm *truy nhập môi trường* cũng được dùng thay cho *truy nhập bus*. Tuy nhiên, giống như cách dùng khái niệm chung "bus trường" không chỉ dừng lại ở các hệ thống có cấu trúc bus, "truy nhập bus" cũng thường được dùng như một khái niệm chung.

Phương pháp truy nhập bus là một trong những vấn đề cơ bản đối với các hệ thống bus, bởi mỗi phương pháp có những ảnh hưởng khác nhau tới các tính năng kỹ thuật của hệ thống. Cụ thể, ta phải quan tâm tới ít

<!-- PAGE pdf=70 book=55 -->
nhất ba khía cạnh: *độ tin cậy*, *tính năng thời gian thực* và *hiệu suất sử dụng đường truyền*. Tính năng thời gian thực ở đây là khả năng đáp ứng nhu cầu trao đổi thông tin một cách kịp thời và tin cậy. Còn hiệu suất sử dụng đường truyền là mức độ khai thác, sử dụng đường truyền.

Ba yếu tố liên quan tới việc đánh giá tính năng thời gian thực là *thời gian đáp ứng tối đa*, *chu kỳ bus* và *độ rung* (*jitter*). Thời gian đáp ứng tối đa đối với một trạm là thời gian tối đa mà hệ thống truyền thông cần để đáp ứng một nhu cầu trao đổi dữ liệu của trạm đó với một trạm bất kỳ khác. Rõ ràng, thời gian đáp ứng tối đa không phải là một thông số cố định, mà là một hàm của độ dài dữ liệu cần trao đổi. Tuy vậy, trong một ứng dụng cụ thể ta thường biết trước độ dài dữ liệu tối đa cũng như độ dài dữ liệu tiêu biểu mà các trạm cần trao đổi. Do vậy, bên cạnh thời gian đáp ứng tối đa người ta cũng quan tâm tới *thời gian đáp ứng tiêu biểu*.

Do đặc trưng trong kỹ thuật tự động hóa, đa số các hệ thống bus được sử dụng ở lĩnh vực này làm việc theo chu kỳ. Chỉ một số các hoạt động truyền thông xảy ra bất thường (ví dụ thông tin cảnh báo, dữ liệu tham số,...), còn phần lớn các dữ liệu được trao đổi định kỳ theo chu kỳ tuần hoàn của bus. Chu kỳ bus là khoảng thời gian tối thiểu mà sau đó các hoạt động truyền thông chính lặp lại như cũ. Trong điều khiển tự động, chu kỳ bus ảnh hưởng tới sự chính xác của chu kỳ lấy mẫu tín hiệu. Lưu ý sự khác nhau giữa chu kỳ bus và nhịp bus (xem phần 2.1).

Có thể dễ thấy, thời gian đáp ứng và chu kỳ bus có liên quan với nhau, nhưng không ở mức độ ràng buộc. Chu kỳ bus lớn thường sẽ làm tăng thời gian đáp ứng. Tuy nhiên, thời gian đáp ứng tối đa có thể nhỏ hoặc lớn hơn một chu kỳ bus, phụ thuộc vào phương pháp truy nhập bus.

Trong một số hệ bus, ví dụ Foundation Fieldbus H1, khái niệm chu kỳ bus không có ý nghĩa bởi các hoạt động giao tiếp tuần hoàn theo chu kỳ được phân tán và thực hiện theo một lịch trình thời gian (*schedule*). Khi đó, độ rung là một thông số quan trọng để đánh giá tính năng thời gian thực. Độ rung được hiểu khoảng thời gian sai lệch giữa thời điểm thực tế một trạm gửi được dữ liệu so với thời điểm đã lập lịch, cũng như giữa thời điểm thực tế một trạm nhận được dữ liệu so với thời điểm mong muốn trong lịch trình.

Hiệu suất sử dụng đường truyền được tính bằng phần trăm thời gian đường truyền được sử dụng thực sự hiệu quả vào việc truyền tải dữ liệu. Đại lượng này phụ thuộc vào mật độ lưu thông và vào phương pháp truy

<!-- PAGE pdf=71 book=56 -->
nhập bus. Mật độ lưu thông thấp dẫn đến hiệu suất thấp, nhưng ngược lại mật độ lưu thông quá cao cũng dẫn đến vấn đề ùn tắc lưu thông và làm giảm hiệu suất. Để đạt được hiệu suất sử dụng đường truyền tối đa, cần phải tính toán hoặc thử nghiệm để tìm ra các thông số cho thiết kế cấu hình mạng, trên cơ sở phương pháp truy nhập bus được áp dụng.

Có thể phân loại cách truy nhập bus thành nhóm các phương pháp tiền định và nhóm các phương pháp ngẫu nhiên (*Hình 2.19*). Với các phương pháp tiền định, trình tự truy nhập bus được xác định rõ ràng. Việc truy nhập bus được kiểm soát chặt chẽ theo cách tập trung ở một trạm chủ (phương pháp *Master/Slave* hay *chủ/tớ*), theo sự qui định trước về thời gian (phương pháp *TDMA*) hoặc phân tán bởi các thành viên (phương pháp *Token Passing*). Nếu mỗi hoạt động truyền thông được hạn chế bởi một khoảng thời gian hoặc một độ dài dữ liệu nhất định, thì thời gian đáp ứng tối đa cũng như chu kỳ bus có thể tính toán được. Các hệ thống này vì thế được gọi có tính năng thời gian thực.

> **[HÌNH VẼ - Hình 2.19: Phân loại các phương pháp truy nhập bus]**
> - **Loại hình:** Sơ đồ cây phân loại (sơ đồ khối phân cấp)
> - **Các thành phần & nhãn chữ trong hình:** Gốc: "Phương pháp truy nhập bus". Nhánh cấp 1: "Truy nhập tiền định" và "Truy nhập ngẫu nhiên". Dưới "Truy nhập tiền định": "Kiểm soát tập trung" (Master/Slave, TDMA) và "Kiểm soát phân tán" (Token Passing). Dưới "Truy nhập ngẫu nhiên": "Nhận biết xung đột" (CSMA/CD) và "Tránh xung đột" (CSMA/CA).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Phân cấp từ trên xuống: phương pháp truy nhập bus chia thành hai nhóm tiền định và ngẫu nhiên; nhóm tiền định gồm kiểm soát tập trung (Master/Slave, TDMA) và kiểm soát phân tán (Token Passing); nhóm ngẫu nhiên gồm nhận biết xung đột (CSMA/CD) và tránh xung đột (CSMA/CA).

Ngược lại, trong các phương pháp ngẫu nhiên trình tự truy nhập bus không được quy định chặt chẽ trước, mà để xảy ra hoàn toàn theo nhu cầu của các trạm. Mỗi thành viên trong mạng có thể thử truy nhập bus để gửi thông tin đi bất cứ lúc nào. Để loại trừ tác hại của việc xung đột gây nên, có những phương pháp phổ biến như nhận biết xung đột (*CSMA/CD*) hoặc tránh xung đột (*CSMA/CA*). Nguyên tắc hoạt động của các phương pháp này là khi có xung đột tín hiệu xảy ra, thì ít nhất một trạm phải ngừng gửi và chờ một khoảng thời gian nào đó trước khi thử lại, mặc dù khả năng thành công kể cả lúc này cũng không được đảm bảo. Người ta thường coi

<!-- PAGE pdf=72 book=57 -->
các hệ thông sử dụng các phương pháp này không có khả năng thời gian thực. Tuy nhiên, tùy theo lĩnh vực ứng dụng cụ thể mà yêu cầu về tính năng thời gian thực cũng khác nhau.

### 2.5.2 Chủ/tớ (Master/Slave)

Trong phương pháp chủ/tớ, một trạm chủ (*master*) có trách nhiệm chủ động phân chia quyền truy nhập bus cho các trạm tớ (*slave*). Các trạm tớ đóng vai trò bị động, chỉ có quyền truy nhập bus và gửi tín hiệu đi khi có yêu cầu. Trạm chủ có thể dùng phương pháp hỏi tuần tự (*polling*) theo chu kỳ để kiểm soát toàn bộ hoạt động giao tiếp của cả hệ thống. Nhờ vậy, các trạm tớ có thể gửi các dữ liệu thu thập từ quá trình kỹ thuật tới trạm chủ (có thể là một PLC, một PC, v.v...) cũng như nhận các thông tin điều khiển từ trạm chủ.

> **[HÌNH VẼ - Hình 2.20: Phương pháp chủ/tớ]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (cấu trúc bus)
> - **Các thành phần & nhãn chữ trong hình:** Một khối "Master" ở phía trên; bốn khối "Slave" ở phía dưới; một đường bus nằm ngang với các điểm nối (ô vuông đen) cho từng trạm; các mũi tên nét đứt giữa Master và các Slave.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Master và cả bốn Slave đều nối vào cùng một đường bus chung. Các mũi tên nét đứt (logic) đi từ Master tới từng Slave và từ Slave về Master, biểu thị trạm chủ lần lượt hỏi tuần tự (polling) các trạm tớ và các trạm tớ chỉ trả lời/gửi dữ liệu về trạm chủ khi được yêu cầu; không có mũi tên trực tiếp giữa các Slave với nhau.

Trong một số hệ thống, thậm chí các trạm tớ không có quyền giao tiếp trực tiếp với nhau, mà bất cứ dữ liệu cần trao đổi nào cũng phải qua trạm chủ. Nếu hoạt động giao tiếp diễn ra theo chu kỳ, trạm chủ sẽ có trách nhiệm chủ động yêu cầu dữ liệu từ trạm tớ cần gửi và sau đó sẽ chuyển tới trạm tớ cần nhận. Trong trường hợp một trạm tớ cần trao đổi dữ liệu bất thường với một trạm khác phải thông báo yêu cầu của mình khi được trạm chủ hỏi đến và sau đó chờ được phục vụ.

Trình tự được tham gia giao tiếp, hay trình tự được hỏi của các trạm tớ có thể do người sử dụng qui định trước (tiền định) bằng các công cụ tạo lập cấu hình. Trong trường hợp chỉ có một trạm chủ duy nhất, thời gian cần cho trạm chủ hoàn thành việc hỏi tuần tự một vòng cũng chính là thời gian tối thiểu của chu kỳ bus. Do vậy, chu kỳ bus có thể tính toán trước

<!-- PAGE pdf=73 book=58 -->
được một cách tương đối chắc chắn. Đây chính là một trong những yếu tố thể hiện tính năng thời gian thực của hệ thống.

Phương pháp chủ/tớ có một ưu điểm là việc kết nối mạng các trạm tớ đơn giản, đỡ tốn kém bởi gần như toàn bộ "trí tuệ" tập trung tại trạm chủ. Một trạm chủ thường lại là một thiết bị điều khiển, vì vậy việc tích hợp thêm chức năng xử lý truyền thông là điều không khó khăn.

Một nhược điểm của phương pháp kiểm soát tập trung chủ/tớ là hiệu suất trao đổi thông tin giữa các trạm tớ bị giảm do phải dữ liệu phải đi qua khâu trung gian là trạm chủ, dẫn đến giảm hiệu suất sử dụng đường truyền. Nếu hai trạm tớ cần trao đổi một biến dữ liệu đơn giản với nhau (một PLC có thể là trạm tớ), thì trong trường hợp xấu nhất thời gian đáp ứng vẫn có thể kéo dài tới hơn một chu kỳ bus. Một biện pháp để cải thiện tình huống này là cho phép các trạm tớ trao đổi dữ liệu trực tiếp trong một chừng mực được kiểm soát, như *Hình 2.21* minh họa. Tình huống ở đây là trạm tớ 2 muốn gửi dữ liệu cho trạm tớ 1, trong khi trạm tớ 2 lại được trạm chủ hỏi tới sau trạm tớ 1. Sau khi trạm chủ yêu cầu trạm tớ 1 nhận dữ liệu (*receive_request*) và trạm tớ 2 gửi dữ liệu (*send_request*), trạm tớ 2 có thể gửi trực tiếp tới trạm tớ 1 (*send_data*). Nhận được lệnh kết thúc từ trạm tớ 2 (*send_completed*), trạm tớ 1 sẽ có trách nhiệm thông báo ngược trở lại trạm chủ (*receive_completed*). Như vậy, việc truy nhập đường truyền cũng không bị chồng chéo lên nhau, mà hai trạm tớ vẫn trao đổi được dữ liệu nội trong một chu kỳ bus.

> **[HÌNH VẼ - Hình 2.21: Cải thiện trao đổi dữ liệu giữa hai trạm tớ]**
> - **Loại hình:** Biểu đồ tuần tự (sequence diagram, kiểu UML) mô tả trình tự thông báo
> - **Các thành phần & nhãn chữ trong hình:** Ba đối tượng ở trên cùng (từ trái sang phải): "Master", "Slave 1", "Slave 2", mỗi đối tượng có một đường sống nét đứt kéo xuống dưới; các thông báo được đánh số: "1: receive_request", "2: send_request", "3: send_data", "4: send_completed", "5: receive_completed".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Trình tự từ trên xuống: (1) Master → Slave 1: receive_request (yêu cầu Slave 1 nhận dữ liệu); (2) Master → Slave 2: send_request (yêu cầu Slave 2 gửi dữ liệu); (3) Slave 2 → Slave 1: send_data (Slave 2 gửi dữ liệu trực tiếp cho Slave 1, không qua Master); (4) Slave 2 → Slave 1: send_completed (báo kết thúc gửi); (5) Slave 1 → Master: receive_completed (Slave 1 báo ngược lại cho Master đã nhận xong). Nhờ đó hai trạm tớ trao đổi được dữ liệu trong một chu kỳ bus mà không chồng chéo truy nhập đường truyền.

<!-- PAGE pdf=74 book=59 -->
Một hạn chế nữa của phương pháp này là độ tin cậy của hệ thống truyền thông phụ thuộc hoàn toàn vào một trạm chủ duy nhất. Trong trường hợp có xảy ra sự cố trên trạm chủ thì toàn bộ hệ thống truyền thông ngừng làm việc. Một cách khắc phục là sử dụng một trạm tớ đóng vai trò giám sát trạm chủ và có khả năng thay thế trạm chủ khi cần thiết.

Chính vì hai lý do nêu trên, phương pháp chủ/tớ chỉ được dùng phổ biến trong các hệ thống bus cấp thấp, tức bus trường hay bus thiết bị, khi việc trao đổi thông tin hầu như chỉ diễn ra giữa trạm chủ là thiết bị điều khiển và các trạm tớ là thiết bị trường hoặc các module vào/ra phân tán. Trong trường hợp giữa các thiết bị tớ có nhu cầu trao đổi dữ liệu trực tiếp, trạm chủ chỉ có vai trò phân chia quyền truy nhập bus chứ không kiểm soát hoàn toàn hoạt động giao tiếp trong hệ thống.

### 2.5.3 TDMA

Trong phương pháp kiểm soát truy nhập phân chia thời gian TDMA (*Time Division Multiple Access*), mỗi trạm được phân một thời gian truy nhập bus nhất định. Các trạm có thể lần lượt thay nhau gửi thông tin trong khoảng thời gian cho phép - gọi là *khe thời gian* hay *lát thời gian* (*time slot*, *time slice*) - theo một tuần tự qui định sẵn. Việc phân chia này được thực hiện trước khi hệ thống đi vào hoạt động (tiền định). Khác với phương pháp chủ/tớ, ở đây có thể có hoặc không có một trạm chủ. Trong trường hợp có một trạm chủ thì vai trò của nó chỉ hạn chế ở mức độ kiểm soát việc tuân thủ đảm bảo giữ đúng lát thời gian của các trạm khác. Mỗi trạm đều có khả năng đảm nhiệm vai trò chủ động trong giao tiếp trực tiếp với các trạm khác.

> **[HÌNH VẼ - Hình 2.22: Phương pháp TDMA]**
> - **Loại hình:** Giản đồ phân chia thời gian (khe thời gian trong một chu kỳ bus)
> - **Các thành phần & nhãn chữ trong hình:** Một dải nằm ngang chia thành các ô liên tiếp (từ trái sang phải): "1", "2", "...", "N", "Theo yêu cầu", sau đó là một ô trống (bắt đầu chu kỳ kế tiếp). Bên dưới có mũi tên hai đầu ghi "Chu kỳ bus (chu kỳ TDMA)".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Mũi tên chu kỳ bus trải từ đầu ô "1" đến hết ô "Theo yêu cầu": mỗi chu kỳ TDMA gồm các lát thời gian cố định 1…N dành cho các trạm trao đổi dữ liệu định kỳ, tiếp theo là một khoảng dự trữ "Theo yêu cầu" cho trao đổi dữ liệu bất thường; sau đó chu kỳ lặp lại.

*Hình 2.22* minh họa cách phân chia thời gian cho các trạm trong một chu kỳ bus. Ngoài các lát thời gian phân chia cố định cho các trạm dùng để trao đổi dữ liệu định kỳ (đánh số từ 1 tới N), thường còn có một khoảng dự trữ dành cho việc trao đổi dữ liệu bất thường theo yêu cầu, ví dụ gửi thông tin cảnh báo, mệnh lệnh đặt cấu hình, dữ liệu tham số, setpoint,...

<!-- PAGE pdf=75 book=60 -->
Về nguyên tắc, TDMA có thể thực hiện theo nhiều cách khác nhau. Có thể phân chia thứ tự truy nhập bus theo vị trí sắp xếp của các trạm trong mạng, theo thứ tự địa chỉ, hoặc theo tính chất của các hoạt động truyền thông. Cũng có thể kết hợp TDMA với phương pháp chủ/tớ nhưng cho phép các trạm tớ giao tiếp trực tiếp. Có hệ thống lại sử dụng một bức điện tổng hợp có cấu trúc giống như sơ đồ phân chia thời gian trên *Hình 2.22* để các trạm có thể đọc và ghi dữ liệu vào phần tương ứng.

Cũng như phương pháp chủ/tớ, chính vì tính chất tiền định của cách phân chia thời gian mà phương pháp này thích hợp cho các ứng dụng thời gian thực. Trong một số trường hợp, người ta cũng áp dụng kết hợp hai phương pháp chủ/tớ và TDMA.

### 2.5.4 Token Passing

Token là một bức điện ngắn không mang dữ liệu, có cấu trúc đặc biệt để phân biệt với các bức điện mang thông tin nguồn, được dùng tương tự như một chìa khóa. Một trạm được quyền truy nhập bus và gửi thông tin đi chỉ trong thời gian nó được giữ token. Sau khi không có nhu cầu gửi thông tin, trạm đang có token sẽ phải gửi tiếp tới một trạm khác theo một trình tự nhất định. Nếu trình tự này đúng với trình tự sắp xếp vật lý trong một mạch vòng (tích cực hoặc không tích cực), ta dùng khái niệm *Token Ring* (chuẩn IEEE 802.4). Còn nếu trình tự được qui định chỉ có tính chất logic như ở cấu trúc bus (ví dụ theo thứ tự địa chỉ), ta nói tới *Token Bus* (chuẩn IEEE 802.5). Trong mỗi trường hợp đều hình thành một mạch vòng logic.

> **[HÌNH VẼ - Hình 2.23: Hai dạng của phương pháp Token Passing]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (hai sơ đồ đặt cạnh nhau: mạch vòng và bus)
> - **Các thành phần & nhãn chữ trong hình:** Bên trái, nhãn "Token Ring": sáu khối "Trạm 1", "Trạm 2", "Trạm 3", "Trạm 6", "Trạm 5", "Trạm 4" nằm trên một đường tròn (mạch vòng vật lý); ở giữa vòng có khối "Token" với mũi tên cong chỉ chiều quay vòng. Bên phải, nhãn "Token Bus": "Trạm 1" và "Trạm 2" ở phía trên, "Trạm 3", "Trạm 4", "Trạm 5", "Trạm 6" ở phía dưới, tất cả nối vào một đường bus chung nằm ngang; khối "Token" nằm giữa Trạm 1 và Trạm 2 với mũi tên rỗng chỉ từ trái sang phải; các mũi tên rỗng khác chỉ hướng truyền token.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Token Ring: các trạm nối nối tiếp trên mạch vòng vật lý, token được chuyển lần lượt từ trạm này sang trạm kế tiếp theo thứ tự sắp xếp vật lý trên vòng. Token Bus: các trạm nối trên cùng một bus, token được chuyển theo một mạch vòng logic: Trạm 1 → Trạm 2 (mũi tên sang phải phía trên), mũi tên gập xuống bên phải sang Trạm 6, rồi các mũi tên sang trái phía dưới Trạm 6 → Trạm 5 → Trạm 4 → Trạm 3, và mũi tên gập lên bên trái quay về Trạm 1. Trong cả hai dạng đều hình thành một mạch vòng logic.

<!-- PAGE pdf=76 book=61 -->
Một trạm đang giữ token không những được quyền gửi thông tin đi, mà còn có thể có vai trò kiểm soát sự hoạt động một số trạm khác, ví dụ kiểm tra xem có trạm nào xảy ra sự cố hay không. Các trạm không có token cũng có khả năng tham gia kiểm soát, ví dụ như sau một thời gian nhất định mà token không được đưa tiếp, có thể do trạm đang giữ token có vấn đề. Trong trường hợp đó, một trạm sẽ có chức năng tạo một token mới. Chính vì vậy, Token Passing được xếp vào phương pháp kiểm soát phân tán. Trình tự cũng như thời gian được quyền giữ token, thời gian phản ứng và chu kỳ bus tối đa có thể tính toán trước, do vậy phương pháp truy nhập này cũng được coi là có tính tiền định.

Trong thời gian xác lập cấu hình, các trạm có thể dự tính về thời gian dùng token của mình, từ đó đi tới thỏa thuận một chu kỳ bus thích hợp để tất cả các trạm đều có quyền tham gia gửi thông tin và kiểm soát hoạt động truyền thông của mạng. Việc kiểm soát bao gồm các công việc sau:

- *Giám sát token*: Nếu do một lỗi nào đó mà token bị mất hoặc gia bội, cần phải thông báo xóa các token cũ và tạo một token mới.
- *Khởi tạo token*: Sau khi khởi động một trạm được chỉ định có trách nhiệm tạo một token mới.
- *Tách trạm ra khỏi mạch vòng logic*: Một trạm có sự cố phải được phát hiện và tách ra khỏi trình tự được nhận token.
- *Bổ sung trạm mới*: Một trạm mới được kết nối mạng, một trạm cũ được thay thế hoặc đưa trở lại sử dụng phải được bổ sung vào mạch vòng logic để có quyền nhận token.

Token Passing cũng có thể sử dụng kết hợp với phương pháp chủ/tớ, trong đó mỗi trạm có quyền giữ token là một trạm chủ, hay còn được gọi là trạm tích cực. Phương pháp kết hợp này còn được gọi là nhiều chủ (*Multi-Master*), tiêu biểu trong hệ PROFIBUS. Các trạm chủ này có thể là các bộ điều khiển hoặc các máy tính lập trình, còn các trạm tớ (trạm không tích cực) là các thiết bị vào/ra phân tán, các thiết bị trường thông minh. Mỗi trạm chủ quản lý quyền truy nhập của một số trạm tớ trực thuộc, trong khi giữa các trạm chủ thì quyền truy nhập bus được phân chia theo cách chuyển token. Tuy nhiên, một trạm đóng vai trò là chủ ở đây không bắt buộc phải có các trạm tớ trực thuộc.

<!-- PAGE pdf=77 book=62 -->
> **[HÌNH VẼ - Hình 2.24: Truy nhập bus kết hợp nhiều chủ (Multi-Master)]**
> - Các khối/nhãn chữ trong hình:
>   - Hàng trên gồm 5 trạm chủ (`Master`) nối tiếp nhau bằng các mũi tên chuyển token tạo thành mạch vòng khép kín, đánh dấu `(1)`.
>   - Chính giữa là đường truyền bus ngang có 9 bộ ghép nối vật lý nối với 5 trạm `Master` ở trên và 4 trạm `Slave` ở hàng dưới.
>   - Hàng dưới gồm 4 trạm tớ (`Slave`).
>   - Các mũi tên đánh dấu `(2)`: từ `Master` thứ nhất trỏ tới `Slave` thứ nhất; từ `Master` thứ năm trỏ tới `Slave` thứ hai, thứ ba và thứ tư.
>   - Chú thích:
>     - (1) Token passing giữa các trạm tích cực
>     - (2) Master/slave giữa một trạm tích cực và một số trạm không tích cực
> - Cấu trúc/kết nối/ý nghĩa kỹ thuật: Minh họa phương pháp truy nhập bus kết hợp nhiều chủ (Multi-Master): các trạm chủ tích cực luân chuyển token theo mạch vòng logic (1), đồng thời quản lý các trạm tớ không tích cực trực thuộc theo cơ chế chủ/tớ (2).

### 2.5.5 CSMA/CD

CSMA/CD (*Carrier Sense Multiple Access with Collision Detection*) là một phương pháp nổi tiếng cùng với mạng Ethernet (IEEE 802.3).

#### Nguyên tắc làm việc

Theo phương pháp CSMA/CD, mỗi trạm đều có quyền truy nhập bus mà không cần một sự kiểm soát nào. Phương pháp được tiến hành như sau:

- Mỗi trạm đều phải tự nghe đường dẫn (*carrier sense*), nếu đường dẫn rỗi (không có tín hiệu) thì mới được phát.
- Do việc lan truyền tín hiệu cần một thời gian nào đó, nên vẫn có khả năng hai trạm cùng phát tín hiệu lên đường dẫn. Chính vì vậy, trong khi phát thì mỗi trạm vẫn phải nghe đường dẫn để so sánh tín hiệu phát đi với tín hiệu nhận được xem có xảy ra xung đột hay không (*collision detection*).
- Trong trường hợp xảy ra xung đột, mỗi trạm đều phải huỷ bỏ bức điện của mình, chờ một thời gian *ngẫu nhiên* và thử gửi lại.

<!-- PAGE pdf=78 book=63 -->
> **[HÌNH VẼ - Hình 2.25: Minh họa phương pháp CSMA/CD]**
> - Các khối/nhãn chữ trong hình:
>   - 4 giai đoạn nối tiếp theo chiều dọc của cùng một tuyến bus có 3 trạm `A`, `B`, `C`:
>     - `1. carrier sense`: Trạm A nghe đường dẫn rỗi và bắt đầu phát tín hiệu lan truyền về hai phía trên bus.
>     - `2. multiple access`: Tín hiệu từ trạm A đi qua trạm B đang tiến về phía trạm C; lúc này tín hiệu chưa tới nên trạm C vẫn thấy đường dẫn rỗi và bắt đầu phát tín hiệu về hai phía.
>     - `3. collision ...`: Hai tín hiệu gặp nhau và xảy ra xung đột tại điểm gần trạm C (biểu diễn bằng biểu tượng vụ nổ/tia sét).
>     - `4. detection`: Tín hiệu xung đột lan truyền ngược về A và C. Chú thích bên trái: "A phát hiện xung đột, hủy bỏ bức điện / Chờ một thời gian ngẫu nhiên và lặp lại". Chú thích bên phải: "C phát hiện xung đột, hủy bỏ bức điện / Chờ một thời gian ngẫu nhiên và lặp lại".
> - Cấu trúc/kết nối/ý nghĩa kỹ thuật: Minh họa 4 bước cơ bản của cơ chế CSMA/CD khi hai trạm cùng truy nhập đường truyền do độ trễ lan truyền tín hiệu, dẫn đến xung đột, phát hiện xung đột, hủy bức điện và chờ ngẫu nhiên trước khi phát lại.

<!-- PAGE pdf=79 book=64 -->
Nhược điểm của CSMA/CD là tính bất định của thời gian phản ứng. Các trạm đều bình đẳng như nhau nên quá trình chờ ở một trạm có thể lặp đi lặp lại, không xác định được tương đối chính xác thời gian. Hiệu suất sử dụng đường truyền vì thế cũng thấp. Rõ ràng, nếu như không kết hợp thêm với các kỹ thuật khác thì phương pháp này không thích hợp với các cấp thấp, đòi hỏi trao đổi dữ liệu định kỳ, thời gian thực.

#### Điều kiện ràng buộc

Khả năng thực hiện phương pháp CSMA/CD bị hạn chế bởi một điều kiện ràng buộc giữa chiều dài dây dẫn, tốc độ truyền thông và chiều dài bức điện. Chỉ khi một trạm phát hiện được xung đột xảy ra trong khi bức điện chưa gửi xong mới có khả năng hủy bỏ bức điện (có thể chỉ đơn giản bằng cách không gửi tiếp cờ hiệu kết thúc). Còn nếu bức điện đã được gửi đi xong rồi mới phát hiện xảy ra xung đột thì đã quá muộn, một trạm khác có thể đã nhận được và xử lý bức điện với nội dung sai lệch.

Trong trường hợp xấu nhất hai trạm cùng gửi thông tin có thể ở hai đầu của dây dẫn, trạm thứ hai chỉ gửi điện trước khi tín hiệu từ trạm thứ nhất tới một chút. Tín hiệu bị xung đột xảy ra ở đây phải mất thêm một khoảng thời gian nữa đúng bằng thời gian lan truyền tín hiệu $T_S$ mới quay trở lại tới trạm thứ nhất. Như vậy điều kiện thực hiện phương pháp CSMA/CD là thời gian gửi một bức điện phải lớn hơn hai lần thời gian lan truyền tín hiệu, tức:

(Chiều dài bức điện $n$ / Tốc độ truyền $v$) $> 2T_S$

$\Leftrightarrow n/v > 2l/(0{,}66 \cdot 300.000.000)$,

với $l$ là chiều dài dây dẫn và hệ số $k = 0{,}67$

$\Leftrightarrow lv < 100.000.000n$

Đây chính là điều kiện ràng buộc trong việc nâng cao tốc độ và tăng chiều dài dây dẫn. Ví dụ đối với một mạng Fast Ethernet (100Mbit/s) có chiều dài 100m thì một bức điện không thể ngắn hơn 100 bit. Hệ quả của điều kiện ràng buộc này là hiệu suất truyền thông sẽ rất thấp nếu như dữ liệu cần trao đổi không lớn. Một lần nữa, ta thấy rằng phương pháp này không thích hợp lắm cho các hệ thống mạng cấp thấp.

<!-- PAGE pdf=80 book=65 -->
### 2.5.6 CSMA/CA

#### Nguyên tắc làm việc

CSMA/CA là thuật ngữ viết tắt từ *Carrier Sense Multiple Access with Collision Avoidance*. Tương tự như CSMA/CD, mỗi trạm đều phải nghe đường dẫn trước khi gửi cũng như sau khi gửi thông tin. Tuy nhiên, một phương pháp mã hóa bit thích hợp được sử dụng ở đây để trong trường hợp xảy ra xung đột, một tín hiệu sẽ lấn át tín hiệu kia. Ví dụ tương ứng với bit 0 là mức điện áp cao sẽ lấn át mức điện áp thấp của bit 1.

> **[HÌNH VẼ - Hình 2.26: Minh họa phương pháp CSMA/CA]**
> - **Loại hình:** Giản đồ xung-tín hiệu (chuỗi bit theo thời gian của hai trạm phát/nghe).
> - **Các thành phần & nhãn chữ trong hình:**
>   - 4 hàng tín hiệu từ trên xuống: `T1`, `R1`, `T2`, `R2`.
>   - `T1` (thông tin trạm 1 gửi đi): 5 ô bit `0`, `1`, `0*`, `0`, `1`, sau đó mũi tên chỉ sang phải (tiếp tục phát).
>   - `R1` (thông tin trạm 1 nghe được phản hồi từ đường dẫn): 5 ô bit `0`, `1`, `0`, `0`, `1`, sau đó mũi tên chỉ sang phải.
>   - `T2` (thông tin trạm 2 phát đi): 3 ô bit `0`, `1`, `1*`, sau đó dừng (đường thẳng, không còn bit).
>   - `R2` (thông tin trạm 2 nghe được): 3 ô bit `0`, `1`, `0`, sau đó dừng.
>   - Chú thích trỏ vào bit `0*` của T1: "Mức tín hiệu lấn át --> phát tiếp".
>   - Đường kẻ dọc tại ranh giới sau bit thứ 3 của T2/R2, kèm chú thích: "Phát hiện lỗi --> ngừng phát".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Hai trạm cùng phát; hai bit đầu (`0`, `1`) giống nhau. Ở bit thứ 3, trạm 1 phát `0*` còn trạm 2 phát `1*`; bit 0 (mức điện áp cao) lấn át bit 1, nên trên đường dẫn là `0`. Trạm 2 nghe được `0` khác với bit `1` mình gửi → phát hiện xung đột và ngừng phát; trạm 1 nghe được đúng bit mình gửi nên coi như không có xung đột và tiếp tục phát các bit `0`, `1`.

Một tình huống tiêu biểu được minh họa trên *Hình 2.26*. T1 là thông tin do trạm 1 gửi đi và R1 là thông tin trạm 1 nghe được phản hồi từ đường dẫn, T2 là thông tin do trạm 2 phát đi và R2 là thông tin trạm 2 nghe được. Khi hai bức điện khác nhau ở một bit nào đó, trạm thứ hai sẽ phát hiện ra xung đột và ngừng phát, còn trạm thứ nhất có mức tín hiệu lấn át nên coi như không có chuyện gì xảy ra và tiếp tục phát. Trạm thứ hai có thể chờ một thời gian ngẫu nhiên, hoặc chờ khi nào đường dẫn rỗi trở lại sẽ gửi.

#### Điều kiện ràng buộc

Điều kiện để thực hiện theo cơ chế trên là mỗi trạm đều phải nhận được tín hiệu phản hồi tương ứng với bit vừa gửi, trước khi gửi một bit tiếp theo, như vậy mới có khả năng dừng lại kịp thời khi xảy ra xung đột cũng như để bit tiếp theo không bị ảnh hưởng. Như vậy, thời gian bit $T_B$ phải lớn hơn hai lần thời gian lan truyền tín hiệu $T_S$, hay là:

<!-- PAGE pdf=81 book=66 -->
$1/v > 2T_S$, với $v$ là tốc độ truyền

$\Leftrightarrow 1/v > 2l/(0{,}67 \cdot 300.000.000)$

$\Leftrightarrow lv < 100.000.000$

với $l$ là chiều dài dây dẫn và hệ số $k = 0{,}67$. Ví dụ, với tốc độ truyền là 1Mbit/s thì chiều dài dây dẫn phải nhỏ hơn 100m. Rõ ràng, điều kiện ràng buộc ở đây tuy ngặt nghèo hơn so với ở phương pháp CSMA/CD, nhưng không liên quan tới chiều dài tối thiểu của một bức điện.

#### Qui định mức ưu tiên

Mỗi bức điện đều được bắt đầu bằng một dãy bit đặc biệt được gọi là cờ hiệu, sau đó là tới các phần khác như thông tin kiểm soát, địa chỉ,... Đối với phương pháp CSMA/CA, có thể sử dụng mức ưu tiên cho mỗi trạm (hoặc theo loại thông tin) và gắn mã ưu tiên (001, 010, v.v...) vào phần đằng sau cờ hiệu của mỗi bức điện. Bức điện nào có mức ưu tiên cao hơn (tức mã số ưu tiên thấp hơn) sẽ lấn át các bức điện khác. Trong trường hợp sử dụng mức ưu tiên theo trạm, có thể lấy chính địa chỉ của trạm làm mã số ưu tiên. Cũng có thể kết hợp phương pháp định mức ưu tiên theo loại thông tin và theo địa chỉ. Một bức điện có mức ưu tiên cao nhất được xét trước hết theo loại thông tin và sau đó theo địa chỉ trạm.

Nhờ có phương pháp sử dụng mức ưu tiên mà tính năng thời gian thực của hệ thống được cải thiện. Có thể thấy rõ, tuy bị hạn chế về tốc độ truyền và chiều dài dây dẫn, hiệu suất sử dụng đường truyền ở phương pháp này rất cao. Các trạm chỉ gửi thông tin đi khi có nhu cầu và nếu xảy ra xung đột thì một trong hai bức điện vẫn tiếp tục được gửi đi.

## 2.6 Bảo toàn dữ liệu

### 2.6.1 Đặt vấn đề

Trong truyền thông công nghiệp, mặc dù đã sử dụng kỹ thuật truyền tín hiệu số nhưng do tác động của nhiễu và do chất lượng môi trường truyền dẫn mà thông tin được truyền tải cũng không tránh khỏi bị sai lệch. Vấn đề đặt ra là làm thế nào để hạn chế lỗi cũng như khi đã xảy ra lỗi thì phải có biện pháp khắc phục. Có thể phân loại lỗi như sau:

<!-- PAGE pdf=82 book=67 -->
- Lỗi phát hiện được, không sửa được
- Lỗi phát hiện được nhưng sửa được, và
- Lỗi không phát hiện được.

Biện pháp thứ nhất là sử dụng các thiết bị phần cứng cao cấp và các biện pháp bọc lót đường truyền để giảm thiểu tác động của nhiễu. Song đây chỉ là một biện pháp hạn chế mà không thể loại trừ hoàn toàn khả năng bị lỗi. Mặt khác, giá thành cao cũng là một yếu tố cản trở đến việc thực hiện trong công nghiệp.

Bảo toàn dữ liệu chính là phương pháp sử dụng xử lý giao thức để phát hiện và khắc phục lỗi, trong đó phát hiện lỗi đóng vai trò hàng đầu. Khi đã phát hiện được lỗi, có thể có cách khôi phục dữ liệu, hay biện pháp đơn giản hơn là yêu cầu gửi lại dữ liệu. Các phương pháp bảo toàn dữ liệu thông dụng là:

- Parity bit 1 chiều và 2 chiều
- CRC (*Cyclic Redundancy Check*)
- Nhồi bit (*Bit stuffing*).

#### Nguyên lý cơ bản

Nhiệm vụ bảo toàn dữ liệu là một có thể sắp xếp thuộc lớp 2 (lớp liên kết dữ liệu) trong mô hình qui chiếu OSI. Trong quá trình mã hóa nguồn, bên gửi bổ sung một số thông tin phụ trợ, được tính theo một thuật toán qui ước vào bức điện cần gửi đi. Dựa vào thông tin bổ trợ này mà bên nhận có thể kiểm soát và phát hiện ra lỗi trong dữ liệu nhận được (giải mã).

Chú ý rằng kể cả thông tin nguồn và thông tin phụ trợ đều có thể bị lỗi, nên phải cân nhắc quan hệ giữa lượng thông tin nguồn và lượng thông tin phụ trợ, nếu không một phương pháp bảo toàn dữ liệu sẽ không đạt được mong muốn về độ tin cậy của dữ liệu, thậm chí có thể sẽ phản tác dụng. Trước khi phân tích, đánh giá tác dụng của các phương pháp bảo toàn dữ liệu, cần đưa ra một số định nghĩa như dưới đây.

#### Tỉ lệ bit lỗi

*Tỉ lệ bit lỗi p* là thước đo đặc trưng cho độ nhiễu của kênh truyền dẫn, được tính bằng tỉ lệ giữa số bit bị lỗi trên tổng số bit được truyền đi. Nói một cách khác, tỉ lệ bit lỗi chính là xác suất một bit truyền đi bị lỗi. Lưu ý rằng, tỉ lệ bit lỗi xấu nhất không phải là 1, mà là 0,5. Trong trường hợp $p = 1$, tức là bất cứ bit nào truyền đi cũng bị sai lệch, ta chỉ việc đảo lại tất

<!-- PAGE pdf=83 book=68 -->
cả các bit để khôi phục lại dữ liệu. Khi $p = 0{,}5$ tức xác suất cứ hai bit truyền đi lại có một bit bị lỗi thì đường truyền này hoàn toàn không sử dụng được, bởi theo lý thuyết thông tin thì không thể có một phương pháp bảo toàn dữ liệu nào có thể áp dụng tin cậy, có hiệu quả. Trong kỹ thuật, $p = 10^{-4}$ là một giá trị thường chấp nhận được. Một đường truyền có tỉ lệ bit lỗi như vậy có thể thực hiện được tương đối dễ dàng.

#### Tỉ lệ lỗi còn lại

Tỉ lệ lỗi còn lại $R$ là thông số đặc trưng cho độ tin cậy dữ liệu của một hệ thống truyền thông, sau khi đã thực hiện các biện pháp bảo toàn (kể cả truyền lại trong trường hợp phát hiện ra lỗi). Tỉ lệ lỗi còn lại được tính bằng tỉ lệ giữa số bức điện còn bị lỗi không phát hiện được trên tổng số bức điện đã được truyền. Đương nhiên, giá trị này không những phụ thuộc vào tỉ lệ bit lỗi và phương pháp bảo toàn dữ liệu mà còn phụ thuộc vào chiều dài trung bình của các bức điện. Một bức điện càng dài thì xác suất lỗi càng lớn.

#### Thời gian trung bình giữa hai lần lỗi

Tỉ lệ lỗi còn lại là một thông số tương đối khó hình dung, vì vậy trong thực tế người ta hay xét tới thời gian trung bình giữa hai lần lỗi $T_{MTBF}$ (*MTBF = Mean Time Between Failures*). Thông số này có liên quan chặt chẽ tới giá trị tỉ lệ lỗi còn lại:

$T_{MTBF} = n/(v \cdot R)$,

với $n$ là chiều dài bức điện tính bằng bit và $v$ là tốc độ truyền tính bằng bit/s. Giả sử một bức điện có chiều dài $n = 100$ bit được truyền liên tục với tốc độ 1200 bit/s, quan hệ giữa tỉ lệ bit lỗi và thời gian trung bình giữa hai lần lỗi sẽ được thể hiện như sau:

| $R$ | $T_{MTBF}$ |
|---|---|
| $10^{-6}$ | 1 ngày |
| $10^{-10}$ | 26 năm |
| $10^{-14}$ | 260 000 năm |

#### Khoảng cách Hamming (Hamming Distance, HD)

Khoảng cách Hamming (gọi theo nhà khoa học Mỹ R.W. Hamming) là thông số đặc trưng cho độ bền vững của một mã dữ liệu, hay nói cách khác chính là khả năng phát hiện lỗi của một phương pháp bảo toàn dữ liệu. HD có giá trị bằng số lượng bit lỗi tối thiểu mà không đảm bảo chắc

<!-- PAGE pdf=84 book=69 -->
chắn phát hiện được trong một bức điện. Nếu trong một bức điện chỉ có thể phát hiện một cách chắc chắn $k$ bit bị lỗi, thì HD = $k+1$. Ví dụ, nếu một lỗi duy nhất có thể phát hiện được một cách chắc chắn (như trong phương pháp dùng parity bit 1 chiều), thì khoảng cách Hamming là 2. Đây là giá trị tối thiểu mà một phương pháp truyền đòi hỏi. Các hệ thống bus trường thông dụng thường có khoảng cách Hamming là 4, các hệ thống đạt độ tin cậy rất cao với HD = 6.

Theo lý thuyết thông tin thì số lượng bit lỗi chắc chắn phát hiện được không bao giờ lớn hơn lượng thông tin phụ trợ dùng để kiểm lỗi. Đương nhiên, muốn đạt được giá trị HD lớn thì phải tăng lượng thông tin phụ trợ, nhưng ta cũng chú ý khía cạnh phản tác dụng của thông tin phục trợ đã được nhắc tới - khi mà thông tin phụ trợ cũng có thể bị lỗi.

#### Hiệu suất truyền dữ liệu

Hiệu suất truyền dữ liệu $E$ là một thông số đặc trưng cho việc sử dụng hiệu quả các bức điện phục vụ chức năng bảo toàn dữ liệu, được tính bằng tỉ lệ số bit mang thông tin nguồn (bit dữ liệu) không bị lỗi trên toàn bộ số bit được truyền. Ta có:

$E = m\,(1-p)^n/n$

- $m$ - Số lượng bit dữ liệu trong mỗi bức điện
- $n$ - Chiều dài bức điện
- $p$ - Tỉ lệ bit lỗi

*Ví dụ 1:*

- $m$ = 8 bit
- $n$ = 11 bit (1 bit đầu + 8 bit dữ liệu + 1 bit chẵn lẻ + 1 bit cuối)
- $p$ = $10^{-3}$

Hiệu suất truyền dữ liệu $E = 0{,}72$.

*Ví dụ 2:*

- $m$ = 8 bit
- $n$ = 24 bit (4 bit đầu + 8 bit dữ liệu + 8 bit CRC + 4 bit cuối)
- $p$ = $10^{-3}$

Hiệu suất truyền dữ liệu $E = 0{,}325$.

*Ví dụ 3:*

- $m$ = 8 bit
- $n$ = 19 bit (4 start bit + 8 bit dữ liệu + 3 bit CRC + 4 stop bit)

<!-- PAGE pdf=85 book=70 -->
- $p$ = $10^{-3}$

Hiệu suất truyền dữ liệu $E = 0{,}413$.

Rõ ràng, việc tăng lượng thông tin phụ trợ ở một chừng mực nào đó có thể tăng độ tin cậy cho dữ liệu, song hiệu quả truyền dữ liệu vì thế cũng giảm đi. Như đã bàn, nếu tỉ lệ bit lỗi $p = 0{,}5$ thì bức điện nhận được hoàn toàn không có giá trị. Điều đó có nghĩa là, số lượng bit kiểm lỗi không bao giờ cần thiết phải bằng hoặc lớn hơn một nửa số bit dữ liệu. So sánh ví dụ 2 và ví dụ 3, ta sẽ thấy sự lựa chọn 3 bit thông tin kiểm lỗi ở ví dụ 3 đúng đắn hơn trên cả phương diện hiệu quả truyền dữ liệu và độ tin cậy dữ liệu.

### 2.6.2 Bit chẵn lẻ (Parity bit)

Bit chẵn lẻ là một phương pháp kiểm tra lỗi đơn giản, được áp dụng rất rộng rãi. Nguyên tắc làm việc được mô tả như sau. Tuỳ theo tổng số các bit 1 trong thông tin nguồn là chẵn hay lẻ mà ta thêm vào một bit thông tin phụ trợ p = 0 hoặc p = 1, gọi là *parity bit*, hay bit chẵn lẻ. Trong trường hợp này, ta cũng gọi là parity bit một chiều. Phương pháp này rất đơn giản và hiệu quả. Giá trị của bit chẵn lẻ p phụ thuộc vào cách chọn:

- Nếu chọn *parity chẵn*, thì p bằng 0 khi tổng số bit 1 là chẵn.
- Nếu chọn *parity lẻ*, thì p bằng 0 khi tổng số bit 1 là lẻ.

Ví dụ dùng parity chẵn:

| | |
|---|---|
| Dãy bit nguyên bản: | 1001101 |
| Dãy bit gửi đi: | 1001101<u>0</u> |

Giả sử chỉ một hoặc ba bit trong bức điện gửi đi bị đảo, bên nhận sẽ so sánh và phát hiện được. Nhưng chỉ cần hai bit trong một bức điện bị lỗi, thì bên nhận sẽ không phát hiện được nhờ bit chẵn lẻ. Nói một cách khác, số bit lỗi chắc chắn phát hiện được ở đây là chỉ 1. Vì vậy, khoảng cách Hamming của phương pháp bit chẵn lẻ một chiều luôn là 2. Điều này nói lên khả năng phát hiện lỗi thấp, vì vậy bit chẵn lẻ ít khi được dùng độc lập mà thường phải kết hợp với các phương pháp khác.

Như đã nêu, tỉ giữa chiều dài thông tin nguồn và thông tin bổ trợ ảnh hưởng mạnh tới hiệu quả của phương pháp. Ở đây, thông tin bổ trợ chỉ là 1 bit. Trong thực tế, chiều dài thông tin nguồn thường được chọn là 7 hoặc 8 bit. Một ví dụ tiêu biểu sử dụng bit chẵn lẻ đã được nêu trong giao thức UART (xem phần 2.4.2).

<!-- PAGE pdf=86 book=71 -->
### 2.6.3 Bit chẵn lẻ 2 chiều

Phương pháp dùng bit chẵn lẻ hai chiều còn được gọi là phương pháp bảo toàn khối. Dãy bit mang thông tin nguồn được sắp xếp lại thành từng khối vuông (trong tưởng tượng), coi như có hai chiều. Trong thực tế người ta hay chọn 7 hàng và 7 cột. Việc tính bit chẵn lẻ được thực hiện theo cả hai chiều hàng và cột.

Dưới đây là ví dụ một bức điện sử dụng bit chẵn lẻ 2 chiều không bị lỗi, với cấu trúc (7+1) x (7+1) và parity chẵn. Một điểm đáng chú ý là số bit 1 hoặc 0 ở cột p (tính parity theo hàng) cũng giống như ở hàng p (tính parity theo cột), nên bit cuối cùng giao nhau giữa hàng p và cột p có thể tính parity theo hàng hoặc cột.

| | 1. | 2. | 3. | 4. | 5. | 6. | 7. | p |
|---|---|---|---|---|---|---|---|---|
| 1. | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 |
| 2. | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 3. | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 |
| 4. | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| 5. | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 |
| 6. | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 |
| 7. | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| p | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |

Trong trường hợp chỉ một bít bị đảo, ví dụ ở hàng thứ 3 và cột thứ 4 trong bảng sau đây, thì lỗi đó không những phát hiện được, mà ta còn có thể cho rằng lỗi định vị được và vì vậy sửa được.

| | 1. | 2. | 3. | 4. | 5. | 6. | 7. | p |
|---|---|---|---|---|---|---|---|---|
| 1. | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 |
| 2. | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 3. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| 4. | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| 5. | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 |
| 6. | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 |
| 7. | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| p | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |

<!-- PAGE pdf=87 book=72 -->
Tương tự như vậy, hai bit bị lỗi nằm khác hàng và khác cột sẽ phát hiện được và sửa được. Tuy nhiên, nếu hai bit bị lỗi lại nằm cùng một cột hay cùng một hàng, thì chúng chỉ có thể phát hiện nhưng không định vị được.

Trong trường hợp 3 bit bị đảo, bên nhận vẫn chắc chắn phát hiện được có lỗi. Tuy nhiên, một điều rất thú vị là ở đây bên nhận không khẳng định được số lỗi là 1 hay là 3. Xác định nhầm số lỗi ở đây là 1 sẽ dẫn đến nhầm lẫn tai hại khi tìm cách sửa bit lỗi. Lật lại vấn đề ở ví dụ một lỗi hoặc hai lỗi (khác hàng và khác cột) xét ở trên, rõ ràng bên nhận không có cách gì xác định được số lỗi một cách chính xác mà chỉ biết được số lỗi là chẵn hoặc lẻ. Tồi tệ hơn nữa là khi chính các parity bit có thể bị lỗi. Như vậy có thể kết luận rằng ngay cả với phương pháp parity hai chiều này, bên nhận nếu có phát hiện ra lỗi cũng không có khả năng sửa lỗi một cách tin cậy.

| | 1. | 2. | 3. | 4. | 5. | 6. | 7. | p |
|---|---|---|---|---|---|---|---|---|
| 1. | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 |
| 2. | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 3. | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 |
| 4. | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| 5. | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 |
| 6. | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 |
| 7. | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| p | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |

Ta xét tiếp trường hợp 4 bit bị lỗi cùng nằm ở 2 hàng và 2 cột bất kỳ. Cách tính chẵn lẻ theo cả hai chiều đều không phát hiện được, tuy xác suất xảy ra tình huống này rất nhỏ. Vậy khoảng cách Hamming của mã dữ liệu thực hiện theo phương pháp này là 4.

| | 1. | 2. | 3. | 4. | 5. | 6. | 7. | p |
|---|---|---|---|---|---|---|---|---|
| 1. | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 |
| 2. | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 3. | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 |
| 4. | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| 5. | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 |
| 6. | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 |
| 7. | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| p | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |

<!-- PAGE pdf=88 book=73 -->
### 2.6.4 CRC

CRC (*Cyclic Redundancy Check*) còn được gọi là phương pháp mã đa thức hoặc mã vòng. Phương pháp này được sử dụng trong hầu hết các hệ thống truyền thông. Tuy cái tên của nó không biểu hiện nhiều, nhưng ý tưởng ở đây là thông tin kiểm lỗi (ở đây được gọi là *checksum*) phải được tính bằng một thuật toán thích hợp, trong đó giá trị mỗi bit của thông tin nguồn đều được tham gia nhiều lần vào quá trình tính toán.

Để tính toán thông tin kiểm lỗi đó, người ta dùng một "đa thức phát" G (*generator polynomial*) có một dạng đặc biệt. Chính vì thế phương pháp này còn được gọi là phương pháp dùng đa thức. G được qui ước dưới dạng nhị phân, tức các hệ số của nó chỉ có giá trị 1 hoặc 0 tương ứng với các chữ số trong một dãy bit. Ví dụ:

| | |
|---|---|
| Dạng đa thức: | $G = x^7 + x^6 + x^5 + (0x^4 + 0x^3) + x^2 + (0x^1) + 1$ |
| Dạng nhị phân: | G = {11100101} |
| Dạng octal: | G = {345} |

#### Nguyên tắc cơ bản của phương pháp CRC

Giả sử đa thức G có bậc $n$, ví dụ $x^3+x+1$ tương ứng với dãy bit {1011}. Dãy bit mang thông tin nguồn I được thêm vào $n$ bit 0 và coi như một đa thức nhị phân P. Ví dụ thông tin nguồn là {110101} thì sau khi thêm 3 bit 0, ta có dãy bit {110101000} tương ứng với đa thức $P = x^8+x^7+x^5+x^3$.

- Đa thức P được chia cho đa thức G, dựa vào các qui tắc đơn giản của phép trừ không có nhớ như sau:

  1 - 1 = 0  
  0 - 0 = 0  
  1 - 0 = 1  
  0 - 1 = 1

- Không cần quan tâm tới kết quả của phép chia, phần dư R (lấy $n$ chữ số) của phép chia được thay thế vào chỗ của $n$ chữ 0 bổ sung trong P, tức là ta có D = P + R. Theo tính chất của phép chia đa thức nhị phân, nếu D-R chia hết cho G thì D = P+R cũng vậy. R được gọi là *checksum* và D chính là dãy bit được gửi đi thay cho I.
- Giả sử dãy bit nhận được là D' không chia hết cho G thì tức là D khác D', ta có thể khẳng định được rằng bức điện chắc chắn bị lỗi. Ngược lại, nếu D' chia hết cho G, thì xác suất rất cao là bức điện

<!-- PAGE pdf=89 book=74 -->
nhận được không có lỗi. Ta nói "xác suất cao", bởi mỗi bit trong thông tin nguồn tham gia nhiều vòng (*cyclic*) vào tính toán thông tin bổ trợ nên khả năng "dữ kiện sai mà kết quả đúng" là rất ít.

#### Ví dụ minh họa

- Thông tin cần truyền I = 110101
- Đa thức qui ước G = 1011 (tức $x^3 + x + 1$)
- Thêm 3 bit 0 vào thông tin nguồn I, ta có P = 110101000
- Chia đa thức P : G theo kiểu nhị phân

```
 110101000   | 1011
-1011        | 111101
 01100
 -1011
  01111
  -1011
   01000
   -1011
    001100
      -1011
      0111  <--- Phần dư R
```

- Dãy bit được chuyển đi: D = P + R = 110101111
- Giả sử dữ liệu nhận được là D' = 110101111
- Chia đa thức D' : G

  `110101111 : 1011 = 111101`

  Phần dư `0000` -> Xác suất rất cao là không có lỗi

Một điều đáng chú ý là tuy phương pháp CRC có vẻ như phức tạp, nhưng thực sự việc thực hiện nó lại rất đơn giản. Phép chia đa thức nhị phân ở đây được thực hiện thuần túy bởi các phép trừ không có nhớ - hay chính là các phép logic XOR. Bên cạnh đó chỉ cần các phép sao chép và so sánh bit thông thường.

Như ta thấy, khả năng phát hiện lỗi được đặc trưng qua khoảng cách Hamming phụ thuộc hoàn toàn vào cách chọn đa thức qui ước G. Tuy nhiên, để phương pháp này đạt được hiệu quả tối ưu, cần cân nhắc cả tới quan hệ giữa chiều dài của dãy bit mang thông tin nguồn và bậc của đa thức G. Một cách ký hiệu thường được dùng để chỉ quan hệ này được gọi là *mã (m, n)*, trong đó m là tổng số bit và n là số bit mang dữ liệu. Một cấu trúc bức điện theo tiêu chuẩn DIN 19 244:

<!-- PAGE pdf=90 book=75 -->
Tên gọi: Mã (8i+8, 8i), với i = 1...15 là số byte (octet) của dữ liệu  
Lớp cấu trúc (format class): FT2  
Đa thức phát: G = 11100101, tức $x^7 + x^6 + x^5 + x^2 + 1$  
Khoảng cách Hamming: HD = 4

Ví dụ với i = 7, ta sẽ có mã (64, 56), tức bức điện dài 8 byte chứa 7 byte dữ liệu. Trong 8 bit kiểm lỗi có 7 bit là phần dư R được tính theo phương pháp CRC, bit còn lại chính là parity bit chẵn của R, sau đó giá trị mỗi bit lại được đảo lại.

### 2.6.5 Nhồi bit (Bit Stuffing)

Nhồi bit (*bit stuffing*) thường không được coi như một phương pháp bảo toàn dữ liệu độc lập, mà thường được sử dụng với mục đích chính là tạo một dãy bit thuận lợi cho việc đóng gói dữ liệu và mã hóa bit. Các bức điện thường dùng một dãy bit đặc biệt làm cờ hiệu khởi đầu và kết thúc, do vậy đòi hỏi trong phần còn lại không được phép xuất hiện mẫu bit này. Bên cạnh đó, trong quá trình mã hóa bit người ta cũng cố gắng triệt tiêu dòng một chiều bằng cách loại bỏ các chuỗi dài bit 1 liên tục. Vì vậy, người ta tìm cách nhồi thêm một số bit vào dãy bit nguyên bản để tránh xuất hiện một chuỗi dài bit 1 liên tục cũng như tránh trùng lặp với một số mẫu bit đặc biệt. Hiệu ứng phụ của cách làm này chính là tạo điều kiện cho bên nhận dễ phát hiện lỗi hơn, ví dụ trong trường hợp mẫu bit đặc biệt xuất hiện trong phần nội dung của bức điện nhận được.

Phương pháp nhồi bit được thực hiện theo nguyên tắc sau:

- Bên gửi: Nếu trong dữ liệu có $n$ bits 1 đứng liền nhau thì thêm một bit 0 vào ngay sau đó. Như vậy trong dãy bit được chuyển đi không thể xuất hiện $n+1$ bits 1 đi liền nhau.
- Bên nhận: Nếu phát hiện thấy n bits 1 liền nhau mà bit tiếp theo là 0 thì được tách ra, còn nếu là bit 1 thì dữ liệu chắc chắn bị lỗi.

Ví dụ với n = 5 (như ở CAN-Bus):

- Thông tin nguồn I = 0111111
- Thông tin gửi đi D = 011111<u>0</u>1
- Nếu thông tin nhận được D' = 011111<u>0</u>1, bên nhận có thể coi xác suất cao không có lỗi, thông tin nguồn I sẽ được hồi phục bằng cách bỏ đi bit 0 đứng sau năm bit 1 (gạch chân).

<!-- PAGE pdf=91 book=76 -->
- Nếu thông tin nhận được D' = 111111<u>0</u>1, qua mẫu bit đặc biệt bên nhận sẽ phát hiện ra lỗi.

Trong thực tế, cả ba phương pháp bit chẵn lẻ, CRC và nhồi bit đều có thể sử dụng phối hợp. Ví dụ một thông tin nguồn, sau khi đã áp dụng phương pháp CRC, có thể tính bit chẵn lẻ cho phần thông tin bổ sung (R). Toàn bộ dãy bit nhận được có thể lại đưa qua khâu nhồi bit hoặc bức điện có thể được truyền theo từng ký tự UART với kiểm tra chẵn lẻ cho từng ký tự, trước khi thực hiện mã hóa bit.

## 2.7 Mã hóa bit

Mã hóa bit là quá trình chuyển đổi dãy bit (1,0) sang một tín hiệu thích hợp để có thể truyền dẫn trong môi trường vật lý³. Việc chuyển đổi này chính là sử dụng một tham số thông tin thích hợp để mã hóa dãy bit cần truyền tải. Các tham số thông tin có thể được chứa đựng trong biên độ, tần số, pha hoặc sườn xung, v.v... Sự thích hợp ở đây phải được đánh giá dựa theo các yêu cầu kỹ thuật như khả năng chống nhiễu cũng như gây nhiễu, khả năng đồng bộ hóa và triệt tiêu dòng một chiều.

### 2.7.1 Các tiêu chuẩn trong mã hóa bit

#### Tần số của tín hiệu

Các tín hiệu được sử dụng trong truyền dữ liệu thường không phải là các dao động điều hòa, tần số của chúng biến thiên theo thời gian, phụ thuộc vào dãy bit cần mã hóa và phụ thuộc vào phương pháp mã hóa bit. Cần phân biệt giữa tần số tín hiệu và tần số nhịp của bus. Đối với một tốc độ truyền cố định thì tần số nhịp là một hằng số, còn tần số tín hiệu có thể thay đổi. Tuy nhiên tần số tín hiệu cũng tỉ lệ một cách tương đối với tần số nhịp, nó có thể lớn hoặc nhỏ hơn tần số nhịp, tùy theo cách mã hóa bit.

Tần số của tín hiệu ảnh hưởng tới nhiều tính năng của hệ thống. Tín hiệu có tần số càng cao hoặc dải tần rộng một mặt sẽ gây ra suy giảm tín hiệu càng lớn, mặt khác sẽ gây nhiễu điện từ lớn hơn ra môi trường xung quanh. Nhược điểm thứ nhất dẫn đến phải hạn chế chiều dài dây dẫn hoặc

---

³ Mã hóa bit (*bit coding, signal encoding*) là một khái niệm hẹp hơn điều chế (*modulation*).

<!-- PAGE pdf=92 book=77 -->
phải sử dụng các bộ lặp, trong khi nhược điểm thứ hai ảnh hưởng tới hạn chế phạm vi sử dụng. Điều này cũng ảnh hưởng trực tiếp trở lại tới khả năng nâng cao tốc độ truyền. Trong phương pháp truyền tải dải cơ sở thì cách duy nhất để nâng cao tốc độ truyền là tăng tần số nhịp của bus, đồng nghĩa với việc gián tiếp tăng tần số tín hiệu.

Tần số tín hiệu cao cũng đòi hỏi các thiết bị có khả năng làm việc với tần số cao. Đương nhiên, giá thành sản xuất các thiết bị này sẽ là một yếu tố cản trở khả năng ứng dụng.

#### Thông tin đồng bộ hóa có trong tín hiệu

Trong trường hợp chế độ truyền dẫn được chọn là đồng bộ, nếu một phương pháp mã hóa bit tạo ra tín hiệu có mang kèm theo thông tin đồng bộ hóa nhịp sẽ tiết kiệm dây dẫn tín hiệu nhịp. Ví dụ, nếu tín hiệu mang thông tin là một dao động điều hòa có tần số trùng với tần số nhịp của bus hoặc là một bội số của tần số nhịp, tức là ở mỗi nhịp bus đều có ít nhất một xung tín hiệu thì việc đồng bộ hóa giữa bên gửi và bên nhận thông tin sẽ được dễ dàng hơn. Tuy nhiên, các hệ thống thường không yêu cầu tín hiệu đồng bộ có ở mỗi nhịp, mà có thể ở cách quãng đều đặn vài nhịp.

#### Triệt tiêu dòng một chiều

Hiện tượng dòng một chiều sinh ra do một loạt các bit giống nhau (0 hoặc 1) ứng với một mức tín hiệu cao được phát liên tục. Điều này không những gây khó khăn cho việc đồng bộ hóa giữa các đối tác truyền thông, mà còn ảnh hưởng tới nhiều yếu tố kỹ thuật khác.

Cũng để tiết kiệm dây dẫn và đơn giản hóa công việc lắp đặt, đặc biệt trong môi trường dễ cháy nổ, khả năng đồng tải nguồn nuôi cho các thiết bị tham gia mạng với cùng một dây dẫn là rất thiết thực. Dòng nuôi có thể xếp chồng lên tín hiệu mang thông tin, nếu như tín hiệu này không mang sẵn dòng một chiều. Muốn vậy, phương pháp mã hóa bit cần tạo ra sự trung hòa mức tín hiệu ứng với các bit 0 và 1 để triệt tiêu dòng một chiều.

Sự tồn tại dòng một chiều còn gây rất nhiều khó khăn trong kỹ thuật truyền dẫn tín hiệu. Cụ thể, mức độ trôi tín hiệu rất khó xác định một cách đúng mức, dẫn đến việc nhận biết tham số thông tin ví dụ qua giá trị biên độ gặp trở ngại. Chế độ làm việc của các thiết bị thu phát cũng sẽ bị ảnh hưởng bởi sự tồn tại của dòng một chiều. Nếu vượt quá một giới hạn nhất định, dòng một chiều dễ gây phát xung nguy hiểm trong các môi trường dễ cháy nổ.

<!-- PAGE pdf=93 book=78 -->
#### Tính bền vững với nhiễu và khả năng phối hợp nhận biết lỗi

Khả năng kháng nhiễu của một tín hiệu số cũng phụ thuộc nhiều vào phương pháp mã hóa bit. Ví dụ, dải tần càng hẹp thì tín hiệu càng bền vững hơn đối với nhiễu. Hoặc, các phương pháp mã hóa chênh lệch bền vững với nhiễu hơn các phương pháp mã hóa giá trị tuyệt đối, các phương pháp mã hóa điều tần bền vững hơn mã hóa điều biên,...

Nếu một phương pháp mã hóa bit tạo ra một tín hiệu có những đặc thù riêng, theo một mẫu biệt lập thì bên nhận có thêm khả năng để nhận biết lỗi nếu tín hiệu bị sai lệch mà không cần bổ sung thông tin kiểm lỗi.

### 2.7.2 NRZ, RZ

NRZ (*Non-Return To Zero*) là một trong những phương pháp được sử dụng phổ biến nhất trong các hệ thống bus trường. Thực chất, cả NRZ và RZ đều là các phương pháp điều chế biên độ xung. Như trên *Hình 2.27* mô tả, bit 0 và 1 được mã hóa với hai mức biên độ tín hiệu khác nhau, mức tín hiệu này không thay đổi trong suốt chu kỳ bit T (một nhịp bus). Cái tên NRZ được sử dụng, bởi mức tín hiệu không quay trở về không sau mỗi nhịp. Các khả năng thể hiện hai mức có thể là:

- Đất và điện áp dương
- Điện áp âm và đất
- Điện áp âm và điện áp dương cùng giá trị (tín hiệu lưỡng cực)

Một trong những ưu điểm của phương pháp NRZ là tín hiệu có tần số thường thấp hơn nhiều so với tần số nhịp bus. Phương pháp này không thích hợp cho việc đồng bộ hóa, bởi một dãy bit 0 hoặc 1 liên tục không làm thay đổi mức tín hiệu. Tín hiệu không được triệt tiêu dòng một chiều, ngay cả khi sử dụng tín hiệu lưỡng cực, nên không có khả năng đồng tải nguồn.

> **[HÌNH VẼ - Hình 2.27: Mã hóa bit NRZ và RZ]**
> - **Loại hình:** Giản đồ xung-tín hiệu (hai giản đồ đặt cạnh nhau: NRZ bên trái, RZ bên phải).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Cả hai giản đồ dùng cùng dãy bit: `0 1 1 0 1 0 0 1` (8 chu kỳ bit, ngăn cách bởi các vạch nhịp dọc).
>   - Giản đồ trái (NRZ): tín hiệu ở mức thấp với bit 0; ở mức cao suốt cả chu kỳ bit với bit 1. Hai bit 1 liên tiếp (bit 2 và 3) tạo thành một xung cao liền kéo dài 2 chu kỳ, không quay về mức thấp giữa hai bit. Chú thích: "NRZ: 1 ứng với mức tín hiệu cao, 0 với mức thấp trong suốt chu kỳ bit".
>   - Giản đồ phải (RZ): mỗi bit 1 là một xung cao chỉ trong nửa đầu chu kỳ bit, rồi trở về mức thấp; bit 0 ở mức thấp suốt chu kỳ. Hai bit 1 liên tiếp tạo thành hai xung hẹp tách rời. Chú thích: "RZ: 1 ứng với mức tín hiệu cao trong nửa chu kỳ bit T, 0 với mức thấp trong suốt chu kỳ bit".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Thời gian tăng từ trái sang phải. So sánh cho thấy NRZ giữ nguyên mức trong suốt chu kỳ bit (tần số tín hiệu thấp, không tự đồng bộ khi chuỗi bit giống nhau), còn RZ quay về mức không sau nửa chu kỳ của bit 1 (tần số tín hiệu cao hơn, gấp đôi tần số nhịp khi có chuỗi bit 1).

<!-- PAGE pdf=94 book=79 -->
Phương pháp RZ (*Return to Zero*) cũng mã hóa bít 0 và 1 với hai mức tín hiệu khác nhau giống như ở NRZ. Tuy nhiên, như cái tên của nó hàm ý, mức tín hiệu cao chỉ tồn tại trong nửa đầu của chu kỳ bit T, sau đó quay trở lại 0. Tần số cao nhất của tín hiệu chính bằng tần số nhịp bus. Giống như NRZ, tín hiệu mã RZ không mang thông tin đồng bộ hóa, không có khả năng đồng tải nguồn.

### 2.7.3 Mã Manchester

Mã Manchester và các dạng dẫn xuất của nó không những được sử dụng rất rộng rãi trong truyền thông công nghiệp, mà còn phổ biến trong các hệ thống truyền dữ liệu khác. Thực chất, đây là một trong các phương pháp điều chế pha xung, tham số thông tin được thể hiện qua các sườn xung. Bit 1 được mã hóa bằng sườn lên, bit 0 bằng sườn xuống của xung ở giữa chu kỳ bit T, hoặc ngược lại (Manchester-II).

Như thấy rõ trên *Hình 2.28*, đặc điểm của tín hiệu là có tần số tương đương với tần số nhịp bus, các xung của nó có thể sử dụng trong việc đồng bộ hóa giữa bên gửi và bên nhận. Sử dụng tín hiệu lưỡng cực, dòng một chiều sẽ bị triệt tiêu. Do đó phương pháp này thích hợp với các ứng dụng đòi hỏi khả năng đồng tải nguồn. Một điểm đáng chú ý nữa là do sử dụng sườn xung, mã Manchester rất bền vững đối với nhiễu bên ngoài. Nhưng ngược lại, nhiễu xạ của tín hiệu cũng tương đối lớn bởi tần số cao.

> **[HÌNH VẼ - Hình 2.28: Mã hóa bit Manchester-II và AFP]**
> - **Loại hình:** Giản đồ xung-tín hiệu (hai giản đồ đặt cạnh nhau: Manchester-II bên trái, AFP bên phải).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Cả hai giản đồ dùng cùng dãy bit: `0 1 1 0 1 0 0 1` (8 chu kỳ bit, phân cách bởi vạch nhịp dọc).
>   - Giản đồ trái (Manchester-II): tín hiệu xung vuông lưỡng cực (dao động quanh trục giữa), mỗi chu kỳ bit đều có một sườn xung ở giữa chu kỳ; giữa hai bit giống nhau liên tiếp có thêm sườn ở biên chu kỳ. Chú thích: "Manchester-II: 1 ứng với sườn xuống, 0 ứng với sườn lên của xung ở giữa chu kỳ bit".
>   - Giản đồ phải (AFP): tín hiệu nằm trên trục không (mức 0) và chỉ xuất hiện một xung dạng hình chuông khi có thay đổi trạng thái logic: xung dương tại bit thứ 2 (0→1), xung âm tại bit thứ 4 (1→0), xung dương tại bit thứ 5 (0→1), xung âm tại bit thứ 6 (1→0), xung dương tại bit thứ 8 (0→1); không có xung khi bit giữ nguyên (ví dụ bit thứ 3 và thứ 7). Chú thích: "AFP: Thay đổi giữa 0 và 1 được đánh dấu bằng một xung xoay chiều".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Thời gian tăng từ trái sang phải. Manchester-II mã hóa thông tin bằng hướng sườn xung giữa chu kỳ bit (tần số tín hiệu tương đương tần số nhịp, mang thông tin đồng bộ, triệt tiêu dòng một chiều). AFP chỉ đánh dấu sự thay đổi trạng thái logic bằng xung có cực luân phiên (xung xoay chiều).

### 2.7.4 AFP

Với phương pháp xung sườn xoay chiều AFP (*Alternate Flanked Pulse, xung sườn xoay chiều*), mỗi sự thay đổi trạng thái logic được đánh dấu bằng một xung có cực thay đổi luân phiên (xung xoay chiều). Có thể sắp xếp AFP thuộc nhóm các phương pháp điều chế vị trí xung. Ví dụ, thay đổi từ bit 0 sang 1 được mã hóa bằng một xung sườn lên, từ 1 sang 0 bằng một xung sườn xuống (hoặc có thể ngược lại).

<!-- PAGE pdf=95 book=80 -->
Đặc điểm tín hiệu là tần số thấp, không mang thông tin đồng bộ hóa và không tồn tại dòng một chiều. Sử dụng các xung có hình sin ở đây sẽ giảm nhiễu xạ một cách đáng kể. Hơn thế nữa, cũng như mã Manchester, mã AFP rất bền vững đối với tác động của nhiễu từ bên ngoài.

### 2.7.5 FSK

Trong phương pháp điều chế dịch tần số FSK (*Frequency Shift Keying*), hai tần số khác nhau được dùng để mã hóa các trạng thái logic 0 và 1, như được mô tả trên *Hình 2.29*. Đây chính là phương pháp điều chế tần số tín hiệu mang, hay truyền tải dải mang.

> **[HÌNH VẼ - Hình 2.29: Mã hóa dịch tần số FSK]**
> - **Loại hình:** Giản đồ xung-tín hiệu.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Dãy bit phía trên: `0 1 1 0 1 0 0 1` (8 chu kỳ bit).
>   - Tín hiệu hình sin liên tục dao động quanh trục ngang: trong mỗi chu kỳ bit 0 có hai dao động (tần số cao hơn), trong mỗi chu kỳ bit 1 có một dao động (tần số thấp hơn).
>   - Chú thích dưới giản đồ: "FSK: 0 và 1 ứng với các tần số khác nhau".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Thời gian tăng từ trái sang phải. Hai trạng thái logic được phân biệt bằng hai tần số khác nhau của tín hiệu mang hình sin (truyền tải dải mang); tín hiệu điều hòa nên không có dòng một chiều.

Tín hiệu có dạng hình sin, các tần số có thể bằng hoặc là bội số tần số nhịp bus nên có thể dùng để đồng bộ nhịp. Một ưu điểm tiếp theo của phương pháp này là độ bền vững đối với tác động của nhiễu. Nhờ tính chất điều hòa của tín hiệu mà dòng một chiều được triệt tiêu, nên có thể sử dụng chính đường truyền để đồng tải nguồn nuôi các thiết bị kết nối mạng.

Một nhược điểm của FSK là tần số tín hiệu tương đối cao. Điều này một mặt dẫn đến khả năng gây nhiễu mạnh đối với bên ngoài và mặt khác hạn chế việc tăng tốc độ truyền. Thực tế, phương pháp này chỉ được sử dụng cho các hệ thống có tốc độ truyền tương đối thấp.

## 2.8 Kỹ thuật truyền dẫn

Truyền dữ liệu nối tiếp, không đồng bộ là phương pháp được sử dụng chủ yếu trong các hệ thống mạng truyền thông công nghiệp. Với phương pháp này, các bit được truyền từ bên gửi tới bên nhận một cách tuần tự trên cùng một đường truyền. Cũng chính vì không có một đường dây riêng biệt mang tín hiệu nhịp, nên việc đồng bộ hóa thuộc trách nhiệm do bên gửi và bên nhận thỏa thuận trên cơ sở một giao thức truyền thông.

<!-- PAGE pdf=96 book=81 -->
#### Các chuẩn truyền dẫn TIA/EIA

EIA (*Electronic Industry Association*) và TIA (*Telecommunication Industry Association*) là các hiệp hội đã xây dựng và phát triển một số chuẩn giao diện cho truyền thông công nghiệp, trong đó có các chuẩn truyền dẫn nối tiếp. Theo nghĩa truyền thống, một chuẩn truyền dẫn nối tiếp trước hết được hiểu là các qui định được thống nhất về giao diện vật lý giữa các thiết bị cuối xử lý dữ liệu (*Data Terminal Equipment, DTE*) và các thiết bị truyền dữ liệu (*Data Communication Equipment, DCE*). Một ví dụ tiêu biểu của giao diện DTE/DCE là chuẩn RS-232 giữa máy tính và Modem. Tuy vậy, phạm vi sử dụng các chuẩn truyền nối tiếp không chỉ hạn chế ở việc kết nối giữa các DTE và DCE theo nghĩa cổ điển.

Các chuẩn truyền nối tiếp được đề cập tới trong chương mục này là các chuẩn được sử dụng rộng rãi nhất trong truyền thông công nghiệp, đó là EIA/TIA-232, EIA/TIA-422 và đặc biệt là EIA/TIA-485. Trước kia, các chuẩn đó được đặt chữ "RS" ở đầu với nghĩa là "*Recommended Standard*". Sau này, "RS" đã được thống nhất thay thế bằng "EIA/TIA". Chú ý rằng, chữ cái ở cuối mỗi tên chuẩn ký hiệu phiên bản chỉnh lý, bổ sung. Ví dụ, EIA/TIA-232-E chỉ phiên bản chỉnh lý lần thứ năm của RS-232, EIA/TIA-485-A chỉ phiên bản chỉnh lý lần thứ nhất của RS-485.

Các chuẩn truyền dẫn của EIA/TIA được chia thành ba phạm trù sau:

- Các chuẩn giao diện trọn vẹn (*Complete Interface Standards*), ví dụ EIA/TIA-232-F, EIA/TIA-530-A và EIA/TIA-561, đưa ra toàn bộ các qui định về mặt chức năng, về mặt cơ học và về mặt điện học.
- Các chuẩn riêng về điện học (*Electrical Only Standards*), ví dụ EIA/TIA-232-F phần 2, EIA/TIA-422-B và EIA/TIA-485-A, chỉ định nghĩa các thông số về mặt điện học, được trích dẫn trong các chuẩn giao diện trọn vẹn.
- Các chuẩn về chất lượng tín hiệu (*Signal Quality Standards*), ví dụ EIA-334-A, EIA-363 và EIA-404-A, định nghĩa các thuật ngữ và phương pháp cho việc đánh giá chất lượng tín hiệu.

Phần trình bày dưới đây tập trung vào các vấn đề liên quan tới giao diện về mặt điện học của ba chuẩn EIA/TIA-232-F, EIA/TIA-422-B và EIA/TIA-485-A. Để tiện cho việc trình bày cũng như theo dõi, chữ "RS" sẽ được sử dụng trong suốt phần cuối của cuốn sách này. Do vai trò quan trọng tuyệt đối của RS-485 trong mạng truyền thông công nghiệp, chuẩn này sẽ được mô tả kỹ lưỡng nhất.

<!-- PAGE pdf=97 book=82 -->
### 2.8.1 Phương thức truyền dẫn tín hiệu

Tín hiệu được dùng để truyền tải thông tin. Không kể tới môi trường truyền dẫn thì các thành phần cơ bản trong một hệ thống truyền tín hiệu gồm có bộ phát (*transmitter, generator*), hay còn gọi là bộ kích thích (*driver*, ký hiệu là D), và bộ thu (*receiver*, ký hiệu là R). Một thiết bị vừa thu và phát, hay bộ thu phát được gọi với cái tên ghép là *transceiver*.

Hai phương thức truyền dẫn tín hiệu cơ bản được dùng trong các hệ thống truyền thông công nghiệp, đó là phương thức chênh lệch đối xứng (*balanced differential mode*) và phương thức không đối xứng hay phương thức đơn cực (*unbalanced mode, single-ended mode*).

#### Truyền dẫn không đối xứng

Truyền dẫn không đối xứng sử dụng điện áp của một dây dẫn so với đất để thể hiện các trạng thái logic (1 và 0) của một tín hiệu số. Chú ý rằng sự liên quan giữa trạng thái logic của một tín hiệu với trạng thái logic của dãy bit mang thông tin được truyền phụ thuộc vào phương pháp mã hóa bit, tức là giá trị logic của tín hiệu tại một thời điểm không nhất thiết phải đồng nhất với giá trị logic của bit tương ứng mang thông tin.

Một trong những ưu điểm của phương thức truyền dẫn không đối xứng là chỉ cần một đường dây đất chung cho nhiều kênh tín hiệu trong trường hợp cần thiết, như *Hình 2.30* minh họa. Nhờ vậy tiết kiệm được số lượng dây dẫn và các linh kiện ghép nối.

> **[HÌNH VẼ - Hình 2.30: Truyền dẫn không đối xứng (3 kênh, 4 dây dẫn)]**
> - **Loại hình:** Sơ đồ mạch / sơ đồ khối truyền dẫn tín hiệu.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Bên trái (từ trên xuống): bộ phát `D`, bộ thu `R`, bộ phát `D`.
>   - Bên phải (từ trên xuống): bộ thu `R`, bộ phát `D`, bộ thu `R`.
>   - 3 dây tín hiệu ngang nối từng cặp: kênh 1 `D` (trái) → `R` (phải); kênh 2 `D` (phải) → `R` (trái); kênh 3 `D` (trái) → `R` (phải).
>   - 1 dây đất chung ở dưới cùng, hai đầu nối với ký hiệu đất (ground) ở bên trái và bên phải; chân tham chiếu (đất) của tất cả các bộ D và R đều nối về dây đất chung này (các điểm nối được đánh dấu bằng chấm tròn).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Mỗi kênh dùng một dây tín hiệu riêng, điện áp được đo so với đất; ba kênh tín hiệu (hai chiều trái→phải, một chiều phải→trái) dùng chung một dây đất, nên tổng cộng chỉ cần 4 dây dẫn cho 3 kênh — minh họa ưu điểm tiết kiệm dây dẫn của truyền dẫn không đối xứng.

<!-- PAGE pdf=98 book=83 -->
Việc sử dụng đất làm điểm tựa cho việc đánh giá mức tín hiệu bộc lộ một nhược điểm cơ bản là khả năng chống nhiễu kém. Nguyên nhân gây nhiễu ở đây có thể là môi trường xung quanh, sự xuyên âm (*crosstalk*) hoặc do chênh lệch điện áp đất của các đối tác truyền thông. Điều này cũng dẫn đến sự hạn chế về chiều dài dây dẫn cũng như tốc độ truyền.

#### Truyền dẫn chênh lệch đối xứng

Truyền dẫn chênh lệch đối xứng sử dụng điện áp giữa hai dây dẫn (A và B hay dây - và dây +) để biểu diễn trạng thái logic (1 và 0) của tín hiệu, không phụ thuộc vào đất (*Hình 2.31*).

Khái niệm "chênh lệch đối xứng" ở đây được thể hiện qua sự cân xứng (tương đối) về điện áp của hai dây A và B đối với *điện áp chế độ chung* trong điều kiện làm việc bình thường. Một tác động nhiễu ở bên ngoài sẽ làm tăng hay giảm tức thời điện áp ở cả hai dây một giá trị gần tương đương, vì thế tín hiệu ít bị sai lệch. Sự khác nhau về điện áp đất giữa các thiết bị tham gia truyền thông cũng hầu như không ảnh hưởng trực tiếp tới việc đánh giá giá trị logic của tín hiệu. Một nguyên nhân gây nhiễu khác là sự xuyên âm cũng được loại trừ đáng kể khi dùng đôi dây xoắn (*twisted pair*). Những ưu điểm trên đây dẫn đến sự phổ biến của phương thức truyền dẫn chênh lệch đối xứng trong các hệ thống truyền thông tốc độ cao và phạm vi rộng.

> **[HÌNH VẼ - Hình 2.31: Truyền dẫn chênh lệch đối xứng (3 kênh, 7 dây dẫn)]**
> - **Loại hình:** Sơ đồ mạch / sơ đồ khối truyền dẫn tín hiệu.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Bên trái (từ trên xuống): bộ phát `D`, bộ thu `R`, bộ phát `D`.
>   - Bên phải (từ trên xuống): bộ thu `R`, bộ phát `D`, bộ thu `R`.
>   - Mỗi kênh dùng một đôi dây: kênh 1 dây `A` và `B` (D trái → R phải); kênh 2 dây `A'` và `B'` (D phải → R trái); kênh 3 dây `A"` và `B"` (D trái → R phải).
>   - Ở mỗi đầu của mỗi đôi dây có một trở đầu cuối `T` (terminator) nối ngang giữa hai dây (tổng cộng 6 khối `T`).
>   - Một dây đất/tham chiếu chung bao quanh phía dưới, nối với chân tham chiếu của các bộ D và R, hai đầu nối ký hiệu đất (ground) bên trái và bên phải.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Tín hiệu mỗi kênh được biểu diễn bằng điện áp chênh lệch giữa hai dây A và B, không phụ thuộc vào đất; 3 kênh cần 3 × 2 = 6 dây tín hiệu cộng 1 dây đất chung = 7 dây dẫn. Các trở `T` ở hai đầu đôi dây dùng để kết thúc đường truyền (phối hợp trở kháng).

<!-- PAGE pdf=99 book=84 -->
> **[HÌNH VẼ - Hình 2.32: Điện áp chênh lệch đầu ra $V_{OD}$ và điện áp lệch $V_{OS}$]**
> - **Loại hình:** Sơ đồ mạch đo điện áp.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Bộ kích thích `D` (driver) với hai đầu ra: dây `A` (đầu ra không đảo, phía trên) và dây `B` (đầu ra đảo, có vòng tròn đảo, phía dưới); chân đất `C` nối với ký hiệu đất (ground).
>   - Tải đầu ra gồm hai điện trở `27Ω` mắc nối tiếp giữa dây A và dây B; điểm giữa của hai điện trở được đưa ra làm điểm đo.
>   - Mũi tên điện áp: $V_{OD}$ giữa dây A và dây B; $V_{OS}$ từ điểm giữa hai điện trở 27Ω tới đất C; $V_B$ từ dây B tới đất C; $V_A$ từ dây A tới đất C.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** $V_{OD}$ là điện áp chênh lệch đầu ra của bộ kích thích đo qua trở đầu cuối (giữa A và B); $V_{OS}$ là điện áp dịch (offset) đo từ điểm giữa của tải đầu ra so với đất của bộ kích thích; $V_A$, $V_B$ là điện áp từng dây so với đất.

> **[HÌNH VẼ - Hình 2.33: Điện áp chế độ chung $V_{CM}$ và chênh lệch điện áp đất $V_{GPD}$]**
> - **Loại hình:** Sơ đồ mạch truyền dẫn tín hiệu.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Bên trái: bộ kích thích `D` với hai dây ra `A` (trên) và `B` (dưới), đất `C`; có điện trở đầu cuối nối giữa A và B gần phía D.
>   - Bên phải: bộ thu `R` với hai dây vào `A'` và `B'`, đất `C'`; có điện trở đầu cuối nối giữa A' và B' gần phía R.
>   - Mũi tên nhiễu $V_{NOISE}$ (hai mũi tên chéo) tác động từ bên ngoài vào đôi dây ở giữa đường truyền.
>   - Mũi tên điện áp $V_{OS}$ ở phía bộ kích thích (từ đôi dây xuống đất C); $V_{CM}$ ở phía bộ thu (từ đôi dây xuống đất C'); $V_{GPD}$ là chênh lệch điện áp giữa đất C và đất C' (mũi tên ngang từ C sang C').
>   - Hai ký hiệu đất riêng biệt ở C và C'.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Tín hiệu truyền từ D (trái) qua đôi dây A–B / A'–B' tới R (phải). Điện áp chế độ chung tại bộ thu $V_{CM}$ là tổng của điện áp dịch $V_{OS}$ của bộ kích thích, nhiễu $V_{NOISE}$ và chênh lệch điện áp đất $V_{GPD}$ giữa hai thiết bị.

Bốn thông số sau đây chiếm vai trò quan trọng trong phương thức truyền dẫn chênh lệch đối xứng, như được minh họa trên *Hình 2.32* và *Hình 2.33*:

- $V_{OD}$: *Điện áp chênh lệch đầu ra* của bộ kích thích qua trở đầu cuối (giữa hai dây A và B), còn được gọi là điện áp đầu cuối (*termination voltage*) $V_T$. $V_{OD}$ không phụ thuộc vào điện áp của đất. Theo chuẩn qui định thì $V_{OD}$ tối thiểu phải đạt 1.5V tại đầu ra của bộ kích thích. Dọc theo đường dây dài, điện áp này sẽ bị suy giảm bởi điện trở DC hoặc bị sai lệch do nhiễu, tuy nhiên bộ thu chỉ cần mức 200mV để có thể xác định trạng thái logic của tín hiệu.
- $V_{OS}$: *Điện áp dịch* của bộ kích thích (*driver's offset voltage*), còn được gọi là *điện áp chế độ chung đầu ra* $V_{OC}$ (*output common mode voltage*). Nó được xác định bằng chênh lệch từ điểm giữa của tải đầu ra so sánh với đất của bộ kích thích. $V_{OC}$ liên quan trực tiếp tới điện áp chế độ chung $V_{CM}$ (*common mode voltage*).
- $V_{CM}$: *Điện áp chế độ chung*, được tính bằng giá trị trung bình của điện áp hai dây, tức là $V_A$ và $V_B$, có kể tới nhiễu và chênh lệch điện áp đất. $V_{CM}$ cũng được tính như sau:

  $$V_{CM} = V_{OS} + V_{NOISE} + V_{GPD}$$

<!-- PAGE pdf=100 book=85 -->
- $V_{GPD}$: *Chênh lệch điện áp đất* (*ground-potential difference*) giữa các trạm trong một hệ thống. Giới hạn cho giá trị này được qui định cụ thể trong mỗi chuẩn.

#### Trở đầu cuối (terminating resistance)

Thông thường, một tín hiệu được phát đi khi tới một đầu dây sẽ phản xạ ngược trở lại, giống như hiện tượng phản xạ ánh sáng. Khi tốc độ truyền tương đối thấp hoặc dây dẫn tương đối ngắn, sao cho thời gian bit $T_B$ lớn hơn gấp nhiều lần so với thời gian lan truyền tín hiệu $T_S$, tín hiệu phản xạ sẽ suy giảm và triệt tiêu sau một vài lần qua lại, không gây ảnh hưởng tới chất lượng của tín hiệu mang bit dữ liệu được phát tiếp theo. Trong trường hợp khác sẽ xảy ra xung đột tín hiệu, vì vậy người ta dùng một trở kết thúc, hay trở đầu cuối để hấp thụ tín hiệu ban đầu. ý tưởng ở đây là khi một đường dây dẫn dài vô hạn thì sẽ không xảy ra hiện tượng phản xạ tín hiệu. Vì vậy, trở đầu cuối được chọn có giá trị tương đương với trở kháng đặc trưng (trở kháng sóng) của cáp truyền.

### 2.8.2 RS-232

RS-232 (tương ứng với chuẩn châu Âu là CCITT V.24) lúc đầu được xây dựng phục vụ chủ yếu trong việc ghép nối điểm-điểm giữa hai thiết bị đầu cuối (*DTE, Data Terminal Equipment*), ví dụ giữa hai máy tính (PC, PLC, v.v...), giữa máy tính và máy in, hoặc giữa một thiết bị đầu cuối và và một thiết bị truyền dữ liệu (*DCE, Data Communication Equipment*), ví dụ giữa máy tính và Modem (*Hình 2.34*).

> **[HÌNH VẼ - Hình 2.34: Giao tiếp giữa hai máy tính thông qua Modem và RS-232]**
> - **Loại hình:** Sơ đồ cấu trúc kết nối.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Bên trái: máy tính `DTE`, nối với `MODEM (DCE)`.
>   - Bên phải: máy tính `DTE`, nối với `MODEM (DCE)`.
>   - Nhãn phía trên `ĐƯỜNG RS-232` với hai mũi tên cong chỉ vào đoạn nối giữa mỗi DTE và Modem của nó.
>   - Đường nối giữa hai Modem có ký hiệu ngắt quãng (`\\`, đường dài) và mũi tên chỉ từ dưới lên với nhãn `VIỄN THÔNG`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** DTE ↔ (đường RS-232) ↔ Modem (DCE) ↔ (đường viễn thông) ↔ Modem (DCE) ↔ (đường RS-232) ↔ DTE. RS-232 chỉ dùng cho đoạn ghép nối điểm-điểm giữa máy tính và Modem; khoảng cách xa giữa hai Modem do đường viễn thông đảm nhiệm.

Mặc dù tính năng hạn chế, RS-232 là một trong các chuẩn tín hiệu có từ lâu nhất, vì thế được sử dụng rất rộng rãi. Ngày nay, mỗi máy tính cá

<!-- PAGE pdf=101 book=86 -->
nhân đều có một vài cổng RS-232 (cổng COM), có thể sử dụng tự do để nối với các thiết bị ngoại vi hoặc với các máy tính khác. Nhiều thiết bị công nghiệp cũng tích hợp cổng RS-232 phục vụ lập trình hoặc tham số hóa.

#### Đặc tính điện học

RS-232 sử dụng phương thức truyền không đối xứng, tức là sử dụng tín hiệu điện áp chênh lệch giữa một dây dẫn và đất. Mức điện áp được sử dụng dao động trong khoảng từ -15V tới 15V. Khoảng từ 3V đến 15V ứng với giá trị logic 0, khoảng từ -15V đến -3V ứng với giá trị logic 1, như biểu diễn trên *Hình 2.35*.

Chính vì từ -3V tới 3V là phạm vi không được định nghĩa, trong trường hợp thay đổi giá trị logic từ 0 lên 1 hoặc từ 1 xuống 0 một tín hiệu phải vượt qua khoảng quá độ đó trong một thời gian ngắn hợp lý. Ví dụ, tiêu chuẩn DIN 66259 phần 2 qui định độ dốc tối thiểu của một tín hiệu phải là 6V/ms hoặc 3% nhịp xung, tùy theo giá trị nào nhỏ hơn. Điều này dẫn đến việc phải hạn chế về điện dung của các thiết bị tham gia và của cả đường truyền.

> **[HÌNH VẼ - Hình 2.35: Qui định trạng thái logic của tín hiệu RS-232]**
> - **Loại hình:** Sơ đồ mạch (bên trái) và giản đồ mức điện áp tín hiệu (bên phải).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Bên trái: bộ phát `D` và bộ thu `R` nối bằng một dây tín hiệu và một dây đất (mỗi bên có ký hiệu đất); hai đường nét đứt dọc đánh dấu ranh giới giao diện với nhãn `Giao diện RS-232` (các ký hiệu đầu nối `>` trên mỗi dây tại hai ranh giới).
>   - Bên phải: trục điện áp với các mức `+25V`, `+15V`, `+3V` (nét đứt), `-3V` (nét đứt), `-15V`, `-25V`; một đường ngang 0V giữa +3V và -3V.
>   - Vùng từ +3V đến +15V ghi `0` (logic 0); vùng từ -3V đến -15V ghi `1` (logic 1).
>   - Vùng giữa +3V và -3V có mũi tên hai chiều với nhãn dọc `Khu vực quá độ`.
>   - Mũi tên hai chiều dọc từ +25V đến -25V với nhãn dọc `Phạm vi làm việc cho phép`.
>   - Một dạng xung minh họa: từ mức thấp vọt lên gần +15V (logic 0), rồi đi xuống qua khu vực quá độ tới khoảng -15V (logic 1), sau đó trở lại.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** RS-232 truyền không đối xứng (tín hiệu so với đất), mức +3V…+15V là logic 0, -15V…-3V là logic 1, -3V…+3V là khu vực quá độ không định nghĩa; phạm vi làm việc cho phép ±25V.

Tốc độ truyền dẫn tối đa phụ thuộc vào chiều dài dây dẫn. Đa số các hệ thống hiện nay chỉ hỗ trợ tới tốc độ 19.2kBd (chiều dài cho phép 30-50m). Gần đây, sự tiến bộ trong vi mạch đã góp phần nâng cao tốc độ của các modem lên nhiều lần so với ngưỡng 19.2kBd. Hiện nay đã có những mạch thu phát đạt tốc độ 460kBd và hơn nữa, tuy nhiên tốc độ truyền dẫn thực tế lớn hơn 115.2 kBd theo chuẩn RS-232 trong một hệ thống làm việc dựa vào ngắt là một điều khó có thể thực hiện.

<!-- PAGE pdf=102 book=87 -->
Một ưu điểm của chuẩn RS-232 là có thể sử dụng công suất phát tương đối thấp, nhờ trở kháng đầu vào hạn chế trong phạm vi từ 3-7kΩ. Bảng 2.2 dưới đây tóm tắt một số thông số điện học quan trọng của RS-232.

**Bảng 2.2: Tóm tắt các thông số quan trọng của RS-232**

| Thông số | Điều kiện | Tối thiểu | Tối đa |
|---|---|---|---|
| Điện áp đầu ra hở mạch | | | 25V |
| Điện áp đầu ra khi có tải | $3k\Omega \le R_L \le 7k\Omega$ | 5V | 15V |
| Trở kháng đầu ra khi cắt nguồn | $-2V \le V_O \le 2V$ | | 300Ω |
| Dòng ra ngắn mạch | | | 500mA |
| Điện dung tải | | | 2500pF |
| Trở kháng đầu vào | $3V \le V_I \le 25V$ | 3kΩ | 7kΩ |
| Ngưỡng cho giá trị logic 0 | | | 3V |
| Ngưỡng cho giá trị logic 1 | | -3V | |

#### Giao diện cơ học

Chuẩn EIA/TIA-232F qui định ba loại giắc cắm RS-232 là DB-9 (chín chân), DB-25 (25 chân) và ALT-A (26 chân), trong đó hai loại đầu được sử dụng rộng rãi hơn. Loại DB-9 cũng đã được chuẩn hóa riêng trong EIA/TIA-574. Trên *Hình 2.36* là sơ đồ giắc cắm loại 9 chân cũng như chiều các tín hiệu ghép nối giữa một DTE và một DCE, còn trên *Hình 2.37* là sơ đồ giắc cắm 25 chân.

Ý nghĩa của các chân quan trọng được mô tả dưới đây.

- RxD (*Receive Data*): Đường nhận dữ liệu
- TxD (*Transmit Data*): Đường gửi dữ liệu
- DTR (*Data Terminal Ready*): Chân DTR thường ở trạng thái ON khi thiết bị đầu cuối sẵn sàng thiết lập kênh truyền thông. Qua việc giữ mạch DTR ở trạng thái ON, thiết bị đầu cuối cho phép DCE của nó ở chế độ "tự trả lời" chấp nhận lời gọi không yêu cầu. Mạch DTR ở trạng thái OFF chỉ khi thiết bị đầu cuối không muốn DCE của nó chấp nhận lời gọi từ xa (chế độ cục bộ).
- DSR (*Data Set Ready, DCE Ready*): Cả hai modem chuyển mạch DSR sang ON khi một đường truyền thông đã được thiết lập giữa hai bên.

<!-- PAGE pdf=103 book=88 -->
> **[HÌNH VẼ - Hình 2.36: Sơ đồ giắc cắm và chiều tín hiệu RS-232 loại DB-9]**
> - **Loại hình:** Sơ đồ chân giắc cắm (a) và sơ đồ chiều tín hiệu DTE/DCE (b).
> - **Các thành phần & nhãn chữ trong hình:**
>   - **(a) Sơ đồ giắc cắm** (DB-9, 9 chân xếp hai hàng): hàng 5 chân: chân `1` – `DCD`, chân `2` – `RxD`, chân `3` – `TxD`, chân `4` – `DTR`, chân `5` – `GND`; hàng 4 chân: chân `6` – `DSR`, chân `7` – `RTS`, chân `8` – `CTS`, chân `9` – `RI`.
>   - **(b) Sơ đồ chiều tín hiệu** giữa khối `DTE` (trái) và khối `DCE` (phải), các đường theo thứ tự từ trên xuống:
>     - `DCD`: DCE → DTE
>     - `RxD`: DCE → DTE
>     - `TxD`: DTE → DCE
>     - `DTR`: DTE → DCE
>     - `GND`: đường đất chung (không mũi tên)
>     - `DSR`: DCE → DTE
>     - `RTS`: DTE → DCE
>     - `CTS`: DCE → DTE
>     - `RI`: DCE → DTE
>   - Chú giải ký hiệu: `DSR` – Data Set Ready; `RTS` – Request To Send; `CTS` – Clear To Send; `RI` – Ring Indicator; `DCD` – Data Carrier Detect; `RxD` – Receive Data; `TxD` – Transmit Data; `DTR` – Data Terminal Ready; `GND` – Ground.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** DTE gửi dữ liệu qua TxD và các tín hiệu điều khiển DTR, RTS sang DCE; DCE gửi dữ liệu qua RxD và các tín hiệu trạng thái DCD, DSR, CTS, RI về DTE; GND là đất tham chiếu chung (chân 5).

- DCD (*Data Carrier Detect*): Chân DCD được sử dụng để kiểm soát truy nhập đường truyền. Một trạm nhận tín hiệu DCD là OFF sẽ hiểu là trạm đối tác chưa đóng mạch yêu cầu gửi dữ liệu (chân RTS) và vì thế có thể đoạt quyền kiểm soát đường truyền nếu cần thiết. Ngược lại, tín hiệu DCD là ON chỉ thị bên đối tác đã gửi tín hiệu RTS và giành quyền kiểm soát đường truyền.
- RTS (*Request To Send*): Đường RTS kiểm soát chiều truyền dữ liệu. Khi một trạm cần gửi dữ liệu, nó đóng mạch RTS sang ON để báo hiệu với modem của nó. Thông tin này cũng được chuyển tiếp tới modem xa.
- CTS (*Clear To Send*): Khi CTS chuyển sang ON, một trạm được thông báo rằng modem của nó đã sẵn sàng nhận dữ liệu từ trạm và kiểm soát đường điện thoại cho việc truyền dữ liệu đi xa.
- RI (*Ring Indicator*): Khi modem nhận được một lời gọi, mạch RI chuyển ON/OFF một cách tuần tự với chuông điện thoại để báo hiệu cho trạm đầu cuối. Tín hiệu này chỉ thị rằng một modem xa yêu cầu thiết lập liên kết dial-up.

<!-- PAGE pdf=104 book=89 -->
> **[HÌNH VẼ - Hình 2.37: Sơ đồ giắc cắm RS-232 loại DB-25]**
> - **Loại hình:** Sơ đồ chân giắc cắm.
> - **Các thành phần & nhãn chữ trong hình:** Giắc DB-25 gồm 25 chân xếp hai hàng (hàng 13 chân: 1–13, hàng 12 chân: 14–25).
>   - Hàng chân 1–13 (nhãn bên phải):
>     - `1` – Shield
>     - `2` – TxD
>     - `3` – RxD
>     - `4` – RTS
>     - `5` – CTS
>     - `6` – DSR
>     - `7` – GND
>     - `8` – DCD
>     - `9` – Dự trữ
>     - `10` – Dự trữ
>     - `11` – Không sử dụng
>     - `12` – DCD thứ cấp
>     - `13` – CTS thứ cấp
>   - Hàng chân 14–25 (nhãn bên trái):
>     - `14` – TxD thứ cấp
>     - `15` – Định thời phần tử tín hiệu phát
>     - `16` – RxD thứ cấp
>     - `17` – Định thời phần tử tín hiệu thu
>     - `18` – Loopback cục bộ
>     - `19` – RTS thứ cấp
>     - `20` – DTR
>     - `21` – Loopback xa/ Phát hiện c. lượng tín hiệu
>     - `22` – RI
>     - `23` – Chọn tốc độ truyền
>     - `24` – Định thời phần tử tín hiệu thu
>     - `25` – Chế độ thử
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Giắc 25 chân của RS-232: ngoài các tín hiệu chính (TxD chân 2, RxD chân 3, RTS chân 4, CTS chân 5, DSR chân 6, GND chân 7, DCD chân 8, DTR chân 20, RI chân 22) còn có các kênh thứ cấp, tín hiệu định thời, loopback và chọn tốc độ truyền.

#### Chế độ làm việc

Chế độ làm việc của hệ thống RS-232 là hai chiều toàn phần (*full-duplex*), tức là hai thiết bị tham gia cùng có thể thu và phát tín hiệu cùng một lúc. Như vậy, việc thực hiện truyền thông cần tối thiểu 3 dây dẫn - trong đó hai dây tín hiệu nối chéo các đầu thu phát của hai trạm và một dây đất, như a minh họa. Với cấu hình tối thiểu này, việc đảm bảo độ an toàn truyền dẫn tín hiệu thuộc về trách nhiệm của phần mềm.

*Hình 2.38b* minh họa một ví dụ ghép nối trực tiếp giữa hai thiết bị thực hiện chế độ bắt tay (*handshake mode*) không thông qua modem. Qua việc sử dụng các dây dẫn DTR và DSR, độ an toàn giao tiếp sẽ được đảm bảo. Trong trường hợp này, các chân RTS và CTS được nối ngắn. Lưu ý rằng, trong trường hợp truyền thông qua modem, cấu hình ghép nối sẽ khác một chút.

<!-- PAGE pdf=105 book=90 -->
> **[HÌNH VẼ - Hình 2.38: Một số ví dụ ghép nối với RS-232]**
> - **Loại hình:** Sơ đồ ghép nối chân tín hiệu (đấu dây) giữa hai thiết bị RS-232, gồm hai hình con a) và b).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Mỗi thiết bị là một khối có 7 chân tín hiệu theo thứ tự từ trên xuống: `TxD`, `RxD`, `RTS`, `CTS`, `DTR`, `DSR`, `GND`.
>   - Chú giải tên đầy đủ ở giữa hình: TxD = *Transmit Data*; RxD = *Receive Data*; RTS = *Request To Send*; CTS = *Clear To Send*; DTR = *Data Terminal Ready*; DSR = *Data Set Ready*; GND = *Ground*.
>   - Hình con a) *Cấu hình ghép nối tối thiểu*; hình con b) *Chế độ bắt tay*.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:**
>   - a) Cấu hình ghép nối tối thiểu: chỉ dùng 3 dây — TxD của thiết bị trái nối chéo sang RxD của thiết bị phải, TxD của thiết bị phải nối chéo sang RxD của thiết bị trái (mũi tên hướng vào RxD), GND nối thẳng với GND. Các chân RTS, CTS, DTR, DSR không được nối.
>   - b) Chế độ bắt tay: TxD ↔ RxD nối chéo như a); trên mỗi thiết bị chân RTS được nối vòng (cầu nối) về chân CTS của chính thiết bị đó (mũi tên hướng vào CTS); DTR của thiết bị này nối chéo sang DSR của thiết bị kia (mũi tên hướng vào DSR), theo cả hai chiều; GND nối thẳng với GND.

### 2.8.3 RS-422

Khác với RS-232, RS-422 sử dụng tín hiệu điện áp chênh lệch đối xứng giữa hai dây dẫn A và B, nhờ vậy giảm được nhiễu và cho phép tăng chiều dài dây dẫn một cách đáng kể. RS-422 thích hợp cho phạm vi truyền dẫn tới 1200 mét mà không cần bộ lặp. Điện áp chênh lệch dương ứng với trạng thái logic 0 và âm ứng với trạng thái logic 1. Điện áp chênh lệch ở đầu vào bên nhận có thể xuống tới 200mV. Một vài thông số quan trọng được tóm tắt trong bảng 2.3.

**Bảng 2.3: Tóm tắt các thông số quan trọng của RS-422**

| Thông số | Điều kiện | Tối thiểu | Tối đa |
|---|---|---|---|
| Điện áp đầu ra hở mạch | | | ±10V |
| Điện áp đầu ra khi có tải | $R_T$ = 100Ω | ±2 V | |
| Trở kháng đầu ra | | | 100Ω |
| Dòng ra ngắn mạch | | | ±150mA |
| Thời gian quá độ đầu ra | $R_T$ = 100Ω | | 10% $T_B$* |
| Điện áp chế độ chung đầu ra $V_{OC}$ | $R_T$ = 100Ω | | ±3V |
| Độ nhạy cảm đầu vào | -7V ≤ VCM ≤ 7V | | ±200mV |
| Điện áp chế độ chung $V_{CM}$ | | -7V | 7V |
| Trở kháng đầu vào | | 4kΩ | |

\* $T_B$ - Thời gian bit

Trong cấu hình ghép nối tối thiểu cho RS-422 cần một đôi dây dùng truyền dẫn tín hiệu (A và B). Trong cấu hình này chỉ có thể dùng phương pháp truyền một chiều (*simplex*) hoặc hai chiều gián đoạn (*half-duplex*).

<!-- PAGE pdf=106 book=91 -->
tức trong một thời điểm chỉ có một tín hiệu duy nhất được truyền đi. Để thực hiện truyền hai chiều toàn phần (*full-duplex*) ta cần hai đôi dây.

RS-422 có khả năng ghép nối điểm-điểm, hoặc điểm-nhiều điểm trong một mạng đơn giản - cụ thể là duy nhất một trạm được phát và 10 trạm có thể nhận tín hiệu. Tuy vậy, trong thực tế RS-422 thường chỉ được dùng để ghép nối điểm-điểm với mục đích thay thế RS-232 cho khoảng cách truyền thông lớn và tốc độ cao hơn.

Trong cả hai trường hợp sử dụng cấu hình hai dây hay bốn dây, việc sử dụng thêm một dây đất (C) đóng một vai trò khác rất quan trọng, tuy không giúp gì cho việc xác định giá trị logic tương ứng với mức tín hiệu. Trên một khoảng cách vài trăm đến hàng ngàn mét, mức điện áp đất có thể rất khác nhau. Điều cần thiết ở đây là giữ một mức điện áp chế độ chung $V_{CM}$ cho các trạm tham gia ở một giới hạn qui định, nếu không dữ liệu truyền đi sẽ bị mất và các cổng kết nối sẽ bị phá hỏng. Ngưỡng giới hạn qui định cho $V_{CM}$ đối với RS-422 là ±7V.

### 2.8.4 RS-485

#### Đặc tính điện học

Về các đặc tính điện học, RS-485 và RS-422 giống nhau về cơ bản. RS-485 cũng sử dụng tín hiệu điện áp chênh lệch đối xứng giữa hai dây dẫn A và B. Ngưỡng giới hạn qui định cho VCM đối với RS-485 được nới rộng ra khoảng -7V đến 12V, cũng như trở kháng đầu vào cho phép lớn gấp ba lần so với RS-422. Các thông số quan trọng được tóm tắt trong bảng 2.4.

**Bảng 2.4: Tóm tắt các thông số quan trọng của RS-485**

| Thông số | Điều kiện | Tối thiểu | Tối đa |
|---|---|---|---|
| Điện áp đầu ra hở mạch | | ±1,5V | ±6V |
| Điện áp đầu ra khi có tải | $R_{LOAD}$ = 54Ω | ±1,5V | ±5V |
| Dòng ra ngắn mạch | | | ±250mA |
| Thời gian quá độ đầu ra | $R_{LOAD}$ = 54Ω<br>$C_{LOAD}$ = 54pF | | 30% $T_B$* |
| Điện áp chế độ chung đầu ra $V_{OC}$ | $R_{LOAD}$ = 54Ω | -1V | 3V |
| Độ nhạy cảm đầu vào | -7V ≤ $V_{CM}$ ≤ 12V | | ±200mV |
| Điện áp chế độ chung $V_{CM}$ | | -7V | 12V |
| Trở kháng đầu vào | | 12kΩ | |

<!-- PAGE pdf=107 book=92 -->
Đặc tính khác nhau cơ bản của RS-485 so với RS-422 là khả năng ghép nối nhiều điểm, vì thế được dùng phổ biến trong các hệ thống bus trường. Cụ thể, 32 trạm có thể tham gia ghép nối, được định địa chỉ và giao tiếp đồng thời trong một đoạn RS-485 mà không cần bộ lặp.

Để đạt được điều này, trong một thời điểm chỉ một trạm được phép kiểm soát đường dẫn và phát tín hiệu, vì thế một bộ kích thích đều phải đưa về chế độ trở kháng cao mỗi khi rỗi, tạo điều kiện cho các bộ kích thích ở các trạm khác tham gia. Chế độ này được gọi là *tri-state*. Một số vi mạch RS-485 tự động xử lý tình huống này, trong nhiều trường hợp khác việc đó thuộc về trách nhiệm của phần mềm điều khiển truyền thông. Trong mạch của bộ kích thích RS-485 có một tín hiệu vào "Enable" được dùng cho mục đích chuyển bộ kích thích về trạng thái phát tín hiệu hoặc tri-state. Sơ đồ mạch cho bộ kích thích và bộ thu RS-485 được biểu diễn trên *Hình 2.39*.

> **[HÌNH VẼ - Hình 2.39: Sơ đồ bộ kích thích (driver) và bộ thu (receiver) RS-485]**
> - **Loại hình:** Sơ đồ mạch nguyên lý (ký hiệu khuếch đại/bộ đệm vi sai), gồm hai phần: trái "RS-485 Driver", phải "RS-485 Receiver".
> - **Các thành phần & nhãn chữ trong hình:**
>   - RS-485 Driver: khối tam giác ký hiệu `D` có một đầu vào dữ liệu bên trái; hai đầu ra: đầu ra thuận nối tới đường `A`, đầu ra đảo (có vòng tròn phủ định) nối tới đường `B`; tín hiệu `Enable` đưa vào chân điều khiển của bộ kích thích; đường `C` nối với đất (ký hiệu nối đất) chung của mạch.
>   - RS-485 Receiver: khối tam giác ký hiệu `R` có hai đầu vào `A` và `B`; trên sơ đồ có các nguồn áp tượng trưng: `1/2Vi` tại đầu vào A, `-1/2Vi` tại đầu vào B, và `V_CM` (điện áp chế độ chung) tại chân `C`; chân C nối đất.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Bộ kích thích chuyển tín hiệu logic thành điện áp chênh lệch đối xứng trên hai dây A và B; tín hiệu Enable dùng để chuyển bộ kích thích giữa trạng thái phát tín hiệu và trạng thái tri-state (trở kháng cao). Bộ thu nhận điện áp vi sai Vi giữa A và B (mỗi dây lệch ±1/2Vi) chồng lên điện áp chế độ chung $V_{CM}$ so với đất C.

Mặc dù phạm vi làm việc tối đa là từ -6V đến 6V (trong trường hợp hở mạch), trạng thái logic của tín hiệu chỉ được định nghĩa trong khoảng từ ±1,5V đến ±5V đối với đầu ra (bên phát) và từ ±0,2V đến ±5V đối với đầu vào (bên thu), như được minh họa trên *Hình 2.40*.

#### Số trạm tham gia

RS-485 cho phép nối mạng 32 tải đơn vị (*unit load*, UL), ứng với 32 bộ thu phát hoặc nhiều hơn, tùy theo cách chọn tải cho mỗi thiết bị thành viên. Định nghĩa một tải đơn vị được minh họa trên *Hình 2.41*. Thông thường, mỗi bộ thu phát được thiết kế tương đương với một tải đơn vị. Gần đây cũng có những cố gắng giảm tải xuống còn 1/2UL hoặc 1/4UL, tức là tăng trở kháng đầu vào lên hai hoặc bốn lần, với mục đích tăng số trạm lên 64 hoặc 128. Tuy nhiên, tăng số trạm theo cách này sẽ gắn với việc

<!-- PAGE pdf=108 book=93 -->
phải giảm tốc độ truyền thông, vì các trạm có trở kháng lớn sẽ hoạt động chậm hơn.

> **[HÌNH VẼ - Hình 2.40: Qui định trạng thái logic của tín hiệu RS-485]**
> - **Loại hình:** Giản đồ xung-tín hiệu (mức điện áp theo thời gian).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Các mức điện áp kẻ ngang từ trên xuống: `+6V`, `+5V`, `+1.5V/+0.2V` (nét đứt), `-1.5V/-0.2V` (nét đứt), `-5V`, `-6V`; ở giữa có một đường 0V liền nét.
>   - Vùng phía trên (giữa +1.5V/+0.2V và +5V) ghi `0`; vùng phía dưới (giữa -1.5V/-0.2V và -5V) ghi `1`.
>   - Dải giữa hai đường nét đứt +1.5V/+0.2V và -1.5V/-0.2V được chú thích `Khu vực quá độ` (có mũi tên hai chiều).
>   - Mũi tên hai chiều dọc từ +6V đến -6V ghi `Phạm vi làm việc cho phép`.
>   - Dạng sóng tín hiệu: xung chữ nhật tăng lên mức dương (gần +5V, logic 0), rồi giảm xuống mức âm (gần -5V, logic 1), sau đó tăng trở lại; các sườn chuyển mạch đi qua khu vực quá độ.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Điện áp chênh lệch dương tương ứng logic 0, âm tương ứng logic 1. Phạm vi làm việc cho phép là -6V đến +6V; trạng thái logic chỉ được xác định khi điện áp nằm ngoài khu vực quá độ: ±1,5V đến ±5V đối với đầu ra (bên phát) và ±0,2V đến ±5V đối với đầu vào (bên thu).

Giới hạn 32 tải đơn vị xuất phát từ đặc tính kỹ thuật của hệ thống truyền thông nhiều điểm. Các tải được mắc song song và vì thế việc tăng tải sẽ làm suy giảm tín hiệu vượt quá mức cho phép. Theo qui định chuẩn, một bộ kích thích tín hiệu phải đảm bảo dòng tổng cộng 60mA vừa đủ để cung cấp cho:

- Hai trở đầu cuối mắc song song tương ứng tải 60Ω (120Ω tại mỗi đầu) với điện áp tối thiểu 1,5V, tạo dòng tương đương với 25mA
- 32 tải đơn vị mắc song song với dòng 1mA qua mỗi tải (trường hợp xấu nhất), tạo dòng tương đương với 32mA.

> **[HÌNH VẼ - Hình 2.41: Định nghĩa một tải đơn vị]**
> - **Loại hình:** Đồ thị đặc tính dòng - áp (trục hoành: điện áp đầu vào, trục tung: dòng điện).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Trục hoành có các mốc: `-7V`, `-3V`, `5V`, `12V`; trục tung có các mốc: `1mA` (phía trên, nét đứt ngang), `-0.8mA` (phía dưới, nét đứt ngang).
>   - Hai đường thẳng giới hạn tạo vùng tô đậm (vùng cho phép): đường thứ nhất đi từ điểm (-3V, 0) lên tới (12V, 1mA); đường thứ hai đi từ điểm (-7V, -0.8mA) lên tới (5V, 0). Vùng tô bóng nằm giữa đường đặc tính và trục hoành: phía phải trục tung từ 0 đến 12V (trên trục hoành, tới 1mA) và phía trái từ -7V (dưới trục hoành, tới -0.8mA).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Một tải đơn vị (UL) được định nghĩa là tải mà dòng điện đầu vào không vượt quá 1mA tại điện áp 12V và không vượt quá -0,8mA tại điện áp -7V, tức là đặc tính dòng-áp phải nằm trong vùng tô bóng trong phạm vi điện áp chế độ chung -7V đến 12V.

<!-- PAGE pdf=109 book=94 -->
#### Tốc độ truyền tải và chiều dài dây dẫn

Cũng như RS-422, RS-485 cho phép khoảng cách tối đa giữa trạm đầu và trạm cuối trong một đoạn mạng là 1200m, không phụ thuộc vào số trạm tham gia. Tốc độ truyền dẫn tối đa có thể lên tới 10Mbit/s, một số hệ thống gần đây có khả năng làm việc với tốc độ 12Mbit/s. Tuy nhiên có sự ràng buộc giữa tốc độ truyền dẫn tối đa và độ dài dây dẫn cho phép, tức là một mạng dài 1200m không thể làm việc với tốc độ 10MBd. Quan hệ giữa chúng phụ thuộc nhiều vào chất lượng cáp dẫn được dùng cũng như phụ thuộc vào việc đánh giá chất lượng tín hiệu. Một ví dụ đặc trưng được biểu diễn qua đồ thị trên *Hình 2.42*.

Tốc độ truyền tối đa cũng phụ thuộc vào chất lượng cáp mạng, cụ thể là đôi dây xoắn kiểu STP có khả năng chống nhiễu tốt hơn loại UTP và vì thế có thể truyền với tốc độ cao hơn. Có thể sử dụng các bộ lặp để tăng số trạm trong một mạng, cũng như chiều dài dây dẫn lên nhiều lần, đồng thời đảm bảo được chất lượng tín hiệu.

> **[HÌNH VẼ - Hình 2.42: Quan hệ giữa tốc độ truyền và chiều dài dây dẫn tối đa trong RS-422/RS-485 sử dụng đôi dây xoắn AWG 24.]**
> - **Loại hình:** Đồ thị (thang logarit cả hai trục).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Trục tung: `Chiều dài dây (m)`, các mốc `3`, `12`, `30`, `300`, `1200`, `3000`.
>   - Trục hoành: `Tốc độ truyền tải (bit/s)`, các mốc `100`, `1k`, `10k`, `100k`, `1M`, `10M`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Đường đặc tính nằm ngang ở mức 1200m từ tốc độ 100 bit/s đến khoảng 100 kbit/s (chiều dài tối đa 1200m không đổi); từ khoảng 100 kbit/s trở lên đường đặc tính đi xuống tuyến tính (trên thang log) tới khoảng 12m tại tốc độ 10 Mbit/s, rồi dừng thẳng đứng tại 10M. Nghĩa là tốc độ càng cao thì chiều dài dây dẫn tối đa cho phép càng giảm.

#### Cấu hình mạng

RS-485 là chuẩn duy nhất do EIA đưa ra mà có khả năng truyền thông đa điểm thực sự chỉ dùng một đường dẫn chung duy nhất, được gọi là bus. Chính vì vậy mà nó được dùng làm chuẩn cho lớp vật lý ở đa số các hệ thống bus hiện thời.

Cấu hình phổ biến nhất là sử dụng hai dây dẫn cho việc truyền tín hiệu, như được minh họa trên *Hình 2.43*. Trong trường hợp này, hệ thống chỉ có thể làm việc với chế độ hai chiều gián đoạn (*half-duplex*) và các trạm có thể nhận quyền bình đẳng trong việc truy nhập đường dẫn. Chú ý rằng

<!-- PAGE pdf=110 book=95 -->
đường dẫn được kết thúc bằng hai trở tại hai đầu chứ không được phép ở giữa đường dây. Vì mục đích đơn giản, dây đất không được vẽ ở đây, tuy nhiên trong thực tế việc nối dây đất là rất cần thiết.

> **[HÌNH VẼ - Hình 2.43: Cấu hình mạng RS-485 hai dây]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (sơ đồ mạch kết nối các trạm thu phát lên bus).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Bus gồm 2 dây dẫn song song nằm ngang (đôi dây tín hiệu).
>   - 4 trạm, mỗi trạm là một khung chứa một bộ kích thích `D` (driver) và một bộ thu `R` (receiver): 2 trạm ở hai đầu bus (trái và phải) và 2 trạm ở giữa (treo bên dưới bus).
>   - Hai điện trở đầu cuối `R_T` (ký hiệu $R_T$) mắc giữa hai dây bus, đặt tại hai đầu bus (gần trạm trái và trạm phải).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Tại mỗi trạm, đầu ra thuận và đầu ra đảo (có vòng tròn) của bộ kích thích D và hai đầu vào (thuận, đảo) của bộ thu R cùng được nối song song vào hai dây bus. Tất cả các trạm dùng chung một đôi dây nên chỉ làm việc ở chế độ hai chiều gián đoạn (half-duplex), các trạm có quyền bình đẳng truy nhập đường dẫn. Trở đầu cuối chỉ đặt ở hai đầu đường dây, không đặt ở giữa; dây đất không được vẽ.

Một mạng RS-485 cũng có thể được nối theo kiểu 4 dây, như *Hình 2.44* mô tả. Một trạm chủ (*master*) đóng vai trò điều khiển toàn bộ giao tiếp giữa các trạm kể cả việc truy nhập đường dẫn. Các trạm tớ (*slave*) không thể liên hệ trực tiếp mà đều phải qua trạm chủ. Trạm chủ phát tín hiệu yêu cầu và các trạm tớ có trách nhiệm đáp ứng. Vấn đề kiểm soát thâm nhập đường dẫn ở đây chính là việc khống chế các trạm tớ không trả lời cùng một lúc. Với cấu hình này, việc truyền thông có thể thực hiện chế độ hai chiều toàn phần (*full-duplex*), phù hợp với các ứng dụng đòi hỏi tốc độ truyền tải thông tin cao, tuy nhiên ở đây phải trả giá cho hai đường dây bổ sung.

#### Cáp nối

RS-485 không phải là một chuẩn trọn vẹn mà chỉ là một chuẩn về đặc tính điện học, vì vậy không đưa ra các qui định cho cáp nối cũng như các bộ nối. Có thể dùng đôi dây xoắn, cáp trơn hoặc các loại cáp khác, tuy nhiên đôi dây xoắn là vẫn là loại cáp được sử dụng phổ biến nhất nhờ đặc tính chống tạp nhiễu và xuyên âm.

#### Trở đầu cuối

Do tốc độ truyền thông và chiều dài dây dẫn có thể khác nhau rất nhiều trong các ứng dụng, hầu như tất cả các bus RS-485 đều yêu cầu sử dụng trở đầu cuối tại hai đầu dây. Sử dụng trở đầu cuối có tác dụng chống các hiệu ứng phụ trong truyền dẫn tín hiệu, ví dụ sự phản xạ tín hiệu. Trở đầu cuối dùng cho RS-485 có thể từ 100Ω đến 120Ω. Một sai lầm thường gây

<!-- PAGE pdf=111 book=96 -->
tác hại nghiêm trọng trong thực tế là dùng trở đầu cuối tại mỗi trạm. Đối với một mạng bus có 10 trạm thì trở kháng tạo ra do các trở đầu cuối mắc song song sẽ là 10Ω thay chứ không phải 50Ω như thông thường. Chú ý rằng tải của các trở đầu cuối chiếm phần lớn trong toàn mạch, nên trong trường hợp này hậu quả gây ra là dòng qua các trở đầu cuối sẽ lấn át, các tín hiệu mang thông tin tới các bộ thu sẽ suy yếu mạnh dẫn tới sai lệch hoàn toàn. Một số bộ nối có tích hợp sẵn trở đầu cuối, có thể dùng jumper để chọn chế độ thích hợp tùy theo vị trí của trạm trong mạng.

> **[HÌNH VẼ - Hình 2.44: Cấu hình mạng RS-485 sử dụng 4 dây]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (sơ đồ mạch kết nối master/slave qua bus 4 dây).
> - **Các thành phần & nhãn chữ trong hình:**
>   - `Master` (khung bên trái): chứa một bộ kích thích `D` và một bộ thu `R`.
>   - `Slave` (khung bên phải, ở đầu bus): chứa một bộ thu `R` và một bộ kích thích `D`.
>   - Hai `Slave` ở giữa (treo bên dưới bus), mỗi khung chứa một `D` và một `R`.
>   - Bus gồm 4 dây = 2 đôi dây: đôi trên và đôi dưới.
>   - 4 điện trở đầu cuối `R_T`: mỗi đôi dây có một $R_T$ ở đầu phía Master và một $R_T$ ở đầu phía Slave bên phải.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Đôi dây trên: được điều khiển bởi bộ kích thích D của Master (đầu ra thuận và đảo), và nối tới các bộ thu R của tất cả các Slave (chiều Master → Slave). Đôi dây dưới: nối tới bộ thu R của Master và được điều khiển bởi các bộ kích thích D của các Slave (chiều Slave → Master). Như vậy Master phát yêu cầu trên một đôi dây và các Slave đáp ứng trên đôi dây còn lại, cho phép truyền hai chiều toàn phần (full-duplex); các Slave không liên hệ trực tiếp với nhau mà phải qua Master. Mỗi đôi dây được kết thúc bằng trở đầu cuối ở hai đầu.

Trong trường hợp cáp truyền ngắn và tốc độ truyền thấp, ta có thể không cần dùng trở đầu cuối. Tín hiệu phản xạ sẽ suy giảm và triệt tiêu sau vài lần qua lại. Tốc độ truyền dẫn thấp có nghĩa là chu kỳ nhịp bus dài. Nếu tín hiệu phản xạ triệt tiêu hoàn toàn trước thời điểm trích mẫu ở nhịp tiếp thep (thường vào giữa chu kỳ) thì tín hiệu mang thông tin sẽ không bị ảnh hưởng. Có nhiều phương pháp để chặn đầu cuối một đường dẫn RS-485, như được minh họa trên *Hình 2.45*.

Phương pháp được dùng phổ biến nhất là chỉ dùng một điện trở thuần nối giữa hai dây A và B tại mỗi đầu. Phương pháp này còn được gọi là *chặn song song*. Điện trở được chọn có giá trị tương đương với trở kháng đặc trưng (trở kháng sóng) của cáp nối. Như vậy sẽ không có tín hiệu phản xạ và chất lượng tín hiệu mang thông tin sẽ được đảm bảo. Nhược điểm của phương pháp này là sự hao tổn nguồn tại hai điện trở.

<!-- PAGE pdf=112 book=97 -->
> **[HÌNH VẼ - Hình 2.45: Các phương pháp chặn đầu cuối RS-485/RS-422]**
> - **Loại hình:** Sơ đồ mạch (4 mạch chặn đầu cuối đặt cạnh nhau) kèm bảng so sánh bên dưới.
> - **Các thành phần & nhãn chữ trong hình:** Mỗi mạch có hai dây `A` (trên) và `B` (dưới) kết thúc ở đầu cuối.
>   1. *Không chặn*: hai dây A và B để hở ở đầu cuối, không có phần tử nào.
>   2. *Song song*: một điện trở nối giữa A và B.
>   3. *RC*: một điện trở mắc nối tiếp với một tụ điện, nối giữa A và B.
>   4. *Tin cậy*: ba điện trở mắc nối tiếp theo chiều dọc: từ nguồn `V+` qua một điện trở tới dây A, một điện trở giữa A và B, và một điện trở từ dây B xuống đất (ký hiệu nối đất).
>   - Bảng so sánh dưới hình:
>
> | PHƯƠNG PHÁP: | Không chặn | Song song | RC | Tin cậy |
> |---|---|---|---|---|
> | TỐC ĐỘ: | Thấp | Cao | Trung bình | Cao |
> | C. LƯỢNG: | Kém | Tốt | Hạn chế | Tốt |
> | TỔN HAO NGUỒN: | Thấp | Cao | Thấp | Cao |
>
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Chặn song song và chặn tin cậy cho tốc độ cao, chất lượng tốt nhưng tổn hao nguồn cao; chặn RC có tốc độ trung bình, chất lượng hạn chế, tổn hao nguồn thấp; không chặn chỉ dùng cho tốc độ thấp, chất lượng kém, tổn hao nguồn thấp. Mạch chặn tin cậy (fail-safe biasing) kéo A lên V+ và B xuống đất để tạo thiên áp xác định khi bus rỗi hoặc có sự cố.

Phương pháp thứ hai được gọi là *chặn RC*, sử dụng kết hợp một tụ C mắc nối tiếp với điện trở R. Mạch RC này cho phép khắc phục nhược điểm của cách sử dụng một điện trở thuần nêu trên. Trong lúc tín hiệu ở giai đoạn quá độ, tụ C có tác dụng ngắn mạch và trở R có tác dụng chặn đầu cuối. Khi tụ C đảo chiều sẽ cản trở dòng một chiều và vì thế có tác dụng giảm tải. Tuy nhiên, hiệu ứng thông thấp (*lowpass*) của mạch RC không cho phép hệ thống làm việc với tốc độ cao.

Một biến thể của phương pháp chặn song song cũng được sử dụng rộng rãi có tên là *chặn tin cậy*, bởi nó có tác dụng khác nữa là *tạo thiên áp tin cậy* (*fail-safe biasing*) đảm bảo một dòng tối thiểu cho trường hợp bus rỗi hoặc có sự cố.

#### Nối đất

Mặc dù mức tín hiệu được xác định bằng điện áp chênh lệch giữa hai dây dẫn A và B không có liên quan tới đất, hệ thống RS-485 vẫn cần một đường dây nối đất để tạo một đường thoát cho nhiễu chế độ chung và các dòng khác, ví dụ dòng đầu vào bộ thu. Một sai lầm thường gặp trong thực tế là chỉ dùng hai dây để nối hai trạm. Trong trường hợp như vậy, dòng chế độ chung sẽ tìm cách quay ngược trở lại nguồn phát, bức xạ nhiễu ra môi trường xung quanh, ảnh hưởng tới tính tương thích điện từ của hệ thống. Nối đất sẽ có tác dụng tạo một đường thoát trở kháng nhỏ tại một vị

<!-- PAGE pdf=113 book=98 -->
trị xác định, nhờ vậy giảm thiểu tác hại gây nhiễu. Hơn thế nữa, với cấu hình trở đầu cuối tin cậy, việc nối đất tạo thiên áp sẽ giữ một mức điện áp tối thiểu giữa hai dây A và B trong trường hợp kể cả khi bus rỗi hoặc có sự cố.

### 2.8.5 MBP (IEC 1158-2)

MBP (*<u>M</u>anchester Coded, <u>B</u>us-<u>P</u>owered*) là một kỹ thuật truyền dẫn được đưa ra trong chuẩn IEC 1158-2 cũ nhằm vào các ứng dụng điều khiển quá trình trong công nghiệp chế biến như lọc dầu, hóa chất, nơi có yêu cầu nghiêm ngặt về an toàn cháy nổ và nguồn cung cấp cho các thiết bị trường. Chuẩn IEC 61158-2 mới qui định nhiều kỹ thuật truyền dẫn khác nhau, trong đó có MBP, vì vậy tên mới này được sử dụng để tránh nhầm lẫn.

Như cái tên của nó đã thể hiện, MBP sử dụng mã Manchester, cho phép đồng tải nguồn trên đường bus, chế độ truyền đồng bộ và tốc độ truyền 31,25kbit/s. Về mặt tín hiệu, thực chất MBP cũng sử dụng phương thức truyền dẫn chênh lệch đối xứng, với cáp đôi dây xoắn và trở đầu cuối là 100Ω. Mức điện áp tối đa được qui định nằm trong khoảng 0,75-1V. Trong phạm vi dải tần tín hiệu, các trạm phải có trở kháng rất lớn để việc chia nguồn không ảnh hưởng tới chất lượng truyền tải dữ liệu.

Các điều kiện biên đảm bảo cho việc truyền dẫn an toàn trong môi trường dễ cháy nổ được PTB (*Physikalische Technische Bundesanstalt, Viện Kỹ thuật Vật lý Liên bang Đức*) định nghĩa trong mô hình FISCO (*Fieldbus Intrinsically Safe Concept*). Trong khi chưa có một chuẩn quốc tế chính thức nào cho lĩnh vực này, thì FISCO được công nhận rộng rãi là một mô hình cơ sở cho các hệ thống bus trường làm việc trong môi trường nguy hiểm. Các nguyên tắc sau đây được đưa ra:

- Một đoạn mạng chỉ được phép có một bộ nguồn cung cấp điện
- Trong trạng thái bình thường, mỗi thiết bị trường tiêu hao một dòng cơ sở cố định (≥ 10mA)
- Mỗi thiết bị trường hoạt động như một bộ tiêu hao dòng bị động
- Mỗi đầu dây được kết thúc bằng một trở đầu cuối bị động.

Một số đặc tính cơ bản của chuẩn IEC 1158-2 được tóm tắt trong bảng 2.5

<!-- PAGE pdf=114 book=99 -->
**Bảng 2.5: Một số đặc tính của MBP theo chuẩn IEC 1158-2**

| Chế độ truyền | Đồng bộ |
|---|---|
| Mã hóa bit | Manchester code |
| Tốc độ truyền | 31,25 kbit/s |
| Cáp truyền | Hai đôi dây xoắn STP |
| Cung cấp nguồn từ xa | Tùy chọn, sử dụng đường dây tải dữ liệu |
| Mức bảo vệ cháy nổ | EEx ia/ib và EEx d/m/p/q |
| Topology | Đường thẳng, cây, hình sao hoặc phối hợp |
| Số trạm | Tối đa 32 trong một đoạn, tổng cộng tối đa 126 |
| Số bộ lặp | Tối đa 4 bộ lặp |

Lưu ý rằng, số trạm tối đa trong một đoạn mạng theo qui định là 32, nhưng số trạm thực tế có thể ghép nối được phụ thuộc vào mức bảo vệ được chọn và công suất nguồn nuôi. Trong một mạng an toàn riêng, điện thế cũng như dòng nguồn nuôi cũng bị hạn chế ở một mức nhất định. Bảng 2.6 liệt kê một số thông số cho các bộ cung cấp nguồn chuẩn, với điều kiện tiêu hao nguồn tại mỗi trạm là 10mA. Trong trường hợp tiêu hao nguồn lớn hơn, số lượng trạm tối đa sẽ phải giảm đi theo tỉ lệ tương ứng.

**Bảng 2.6: Một số bộ cung cấp nguồn chuẩn theo IEC 1158-2**

| Kiểu | Mức an toàn riêng | Điện thế | Dòng tối đa | Công suất | Số trạm |
|---|---|---|---|---|---|
| I | EEx ia/ib IIC | 13,5V | 110mA | 1.8W | 9 |
| II | EEx ib IIC | 13,5V | 110mA | 1.8W | 9 |
| III | EEx ib IIB | 13,5V | 250mA | 4.2W | 22 |
| IV | Không | 24V | 500mA | 12W | 32 |

Chiều dài tối đa của một đoạn mạng một mặt phụ thuộc vào công suất nguồn nuôi, mặt khác phụ thuộc vào số trạm tham gia. Có thể tính toán chiều dài này một cách tương đối dựa vào bảng 2.7 Tổng dòng tiêu hao ở cột thứ nhất được tính bằng tổng tiêu hao của các trạm, cộng với dòng dự trữ 9mA mỗi đoạn mạng cho thiết bị ngắt lỗi FDE (*Fault Disconnection Equipment*). Trong điều khiển quá trình, một trạm có sự cố không được phép làm tê liệt cả đoạn mạng. Vì vậy, FDE được tích hợp trong mỗi trạm và có nhiệm vụ tách trạm liên quan ra khỏi đoạn bus, trong trường hợp trạm đó tiêu hao dòng quá lớn vì lý do sự cố bên trong.

<!-- PAGE pdf=115 book=100 -->
**Bảng 2.7: Chiều dài cáp dẫn theo IEC 1158-2**

| Bộ cung cấp nguồn | Kiểu I | Kiểu II | Kiểu III | Kiểu IV | Kiểu IV | Kiểu IV |
|---|---|---|---|---|---|---|
| Điện thế (V) | 13,5 | 13,5 | 13,5 | 24 | 24 | 24 |
| Tổng dòng tiêu hao tối đa (mA) | 110 | 110 | 250 | 110 | 250 | 500 |
| Chiều dài tối đa (m) tiết diện 0,8 mm² | 900 | 900 | 400 | 1900 | 1300 | 650 |
| Chiều dài tối đa (m) tiết diện 1,5 mm² | 1000 | 1500 | 500 | 1900 | 1900 | 1900 |

## 2.9 Ghi chú và tài liệu tham khảo

Cơ sở kỹ thuật truyền thông nói chung và truyền dữ liệu nói riêng thuộc những kiến thức tương đối chuẩn, có thể tìm thấy trong rất nhiều tài liệu khác nhau. Tuy nhiên, mỗi tác giả thường nhìn nhận và trình bày theo quan điểm của phạm vi ứng dụng cụ thể và vì vậy hướng trọng tâm vào các vấn đề khác nhau. Đặc biệt, các tài liệu mới thường đi vào các công nghệ mạng viễn thông tốc độ cao. Đáng tiếc rằng, khía cạnh ứng dụng trong các hệ thống công nghiệp ít được đề cập hơn, và nếu có thì chủ yếu ở các sách và tạp chí tiếng Đức⁴.

Ví dụ, độc giả có thể tìm thấy trong tác phẩm kinh điển của Tanenbaum ([1], ấn bản mới nhất năm 1998) tương đối đầy đủ về các kỹ thuật truyền dữ liệu trong các mạng máy tính. Tuy nhiên, những vấn đề ứng dụng công nghiệp như tính năng thời gian thực, môi trường đặc thù của công nghiệp, chuẩn giao tiếp công nghiệp chỉ được trình bày lẻ tẻ trong một số tạp chí tiếng Anh như các tuyển tập báo cáo hội nghị về các hệ điều khiển phân tán [5]. Trong khi đó, các phần trình bày trong hai tác phẩm tiếng Đức ([3] và [4]) kỹ lưỡng, bao quát và hướng trọng tâm vào ứng dụng trong kỹ thuật tự động hóa hơn cả.

#### Tài liệu tham khảo

[1] Andrew S. Tanenbaum: *Computer Networks*. 3th Edition, Prentice-Hall, 1998.

---

⁴ Cho đến nay, châu Âu và đặc biệt là Đức vẫn luôn đi đầu trong công nghệ bus trường.

<!-- PAGE pdf=116 book=101 -->
[2] ISO 7498: *Information processing systems - Open Systems Interconnection - Basic reference model*. International Standardization Organisation, 1984.

[3] Werner. Kriesel, T. Heimbold, D. Telschow: *Bustechnologien für die Automation*. Hüthig, Heidelberg, 1998.

[4] Gerhard Schnell: *Bussysteme in der Automatisierungstechnik*. Vieweg, Braunschweig/Wiesbaden, 1999.

[5] IFAC: *Distributed Computer Control Systems*. Tuyển tập báo cáo hội nghị IFAC DCCS (hàng năm).

<!-- PAGE pdf=117 book=NA -->
# Chương 3: Các thành phần hệ thống mạng

Chương này giới thiệu các thành phần cơ bản trong một hệ thống mạng truyền thông công nghiệp như phương tiện truyền dẫn, phần cứng và phần mềm giao diện mạng, thiết bị liên kết mạng và các linh kiện mạng khác.

## 3.1 Phương tiện truyền dẫn

Môi trường truyền dẫn hay phương tiện truyền dẫn ảnh hưởng lớn tới chất lượng tín hiệu, tới độ bền vững của tín hiệu với nhiễu bên ngoài và tính tương thích điện từ của hệ thống truyền thông. Tốc độ truyền và khoảng cách truyền dẫn tối đa cho phép cũng phụ thuộc vào sự lựa chọn phương tiện truyền dẫn. Ngoài các đặc tính kỹ thuật, các phương tiện truyền dẫn còn khác nhau ở mức độ tiện lợi sử dụng (lắp đặt, đấu dây) và giá thành. Bên cạnh chuẩn truyền dẫn, mỗi hệ thống bus đều có qui định chặt chẽ về chủng loại và các chỉ tiêu chất lượng của môi trường truyền dẫn được phép sử dụng. Tuy nhiên, trong khi qui định về chuẩn truyền dẫn thuộc lớp vật lý thì môi trường truyền dẫn lại nằm ngoài phạm vi đề cập của mô hình qui chiếu OSI.

Nếu không xét tới các đặc điểm riêng biệt của từng hệ thống mạng cụ thể (ví dụ phương pháp truy nhập bus), tốc độ truyền tối đa của một kênh truyền dẫn phụ thuộc vào (độ rộng) băng thông của kênh truyền. Đối với môi trường không có nhiễu, theo thuyết Nyquist thì:

$$\textit{Tốc độ bit tối đa}\ \text{(bits/s)} = 2H \log_2 X,$$

trong đó $H$ là băng thông của kênh truyền và $X$ là số mức trạng thái tín hiệu được sử dụng trong mã hóa bit. Đối với các hệ thống mạng truyền thông công nghiệp sử dụng tín hiệu nhị phân, ta có $X = 2$ và tốc độ bit (tính bằng bit/s) sẽ không bao giờ vượt quá hai lần độ rộng băng thông.

Bên cạnh sự hạn chế bởi băng thông của kênh truyền dẫn, tốc độ truyền tối đa thực tế còn bị giảm đáng kể bởi tác động của nhiễu. Shannon

<!-- PAGE pdf=118 book=103 -->
đã chỉ ra rằng, tốc độ truyền bit tối đa của một kênh truyền dẫn có băng thông *H* (Hz) và tỉ lệ tín hiệu-nhiễu *S/N* (*signal-to-noise ratio*) được tính theo công thức:

$$\textit{Tốc độ bit tối đa}\ \text{(bits/s)} = H \log_2 (1 + S/N)$$

Từ các phân tích trên đây, ta có thể thấy rằng độ rộng băng thông và khả năng kháng nhiễu là hai yếu tố quyết định tới chất lượng của đường truyền. Bên cạnh đó, khoảng cách truyền tối đa phụ thuộc vào độ suy giảm của tín hiệu trên đường truyền.

Trong kỹ thuật truyền thông nói chung cũng như truyền thông công nghiệp nói riêng, người ta sử dụng các phương tiện truyền dẫn sau:

- Cáp điện: Cáp đồng trục, đôi dây xoắn, cáp trơn
- Cáp quang: Cáp sợi thủy tinh (đa chế độ, đơn chế độ), sợi chất dẻo
- Vô tuyến: Sóng truyền thanh (radio AM, FM), sóng truyền hình (TV), vi sóng (*microwave*), tia hồng ngoại (UV).

Dải tần của một số phương tiện truyền dẫn tiêu biểu được mô tả trên *Hình 3.1*.

> **[HÌNH VẼ - Hình 3.1: Dải tần của các phương tiện truyền dẫn tiêu biểu]**
> - **Loại hình:** Biểu đồ dải tần (trục tần số logarit, các mũi tên hai đầu biểu thị phạm vi tần số của từng phương tiện).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Trục trên `f(Hz)`: các mốc $10^4$, $10^5$, $10^6$, $10^7$, $10^8$, $10^9$, $10^{10}$, $10^{11}$, $10^{12}$, $10^{13}$, $10^{14}$, $10^{15}$, $10^{16}$.
>   - Trục dưới `Dải tần`: `LF`, `MF`, `HF`, `VHF`, `UHF`, `SHF`, `EHF`, `THF` (lần lượt tương ứng khoảng các decade từ $10^5$ tới $10^{12}$ Hz).
>   - Các phương tiện và phạm vi tần số (ước lượng theo hình):
>     - `Đôi dây xoắn`: từ $10^4$ tới khoảng $10^6$ Hz.
>     - `Cáp đồng trục`: từ khoảng $10^5$ tới khoảng $10^9$ Hz.
>     - `AM radio`: khoảng quanh $10^6$ Hz (khoảng $10^{5,5}$ – $10^{6,5}$).
>     - `FM radio`: khoảng quanh $10^8$ Hz.
>     - `TV`: từ khoảng $10^{7,5}$ tới $10^9$ Hz.
>     - `Vệ tinh`: từ khoảng $10^9$ tới khoảng $10^{10,5}$ Hz.
>     - `Vi sóng mặt đất`: từ khoảng $10^9$ tới khoảng $10^{11}$ Hz.
>     - `Sợi quang`: từ khoảng $10^{14}$ tới $10^{15}$ Hz.
>     - `Hồng ngoại`: từ khoảng $10^{14}$ tới $10^{16}$ Hz.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Cho thấy các phương tiện truyền dẫn bằng cáp điện (đôi dây xoắn, cáp đồng trục) hoạt động ở dải tần thấp; radio AM/FM, TV ở dải MF–VHF/UHF; vệ tinh và vi sóng mặt đất ở dải UHF–EHF; sợi quang và hồng ngoại ở dải tần rất cao ($10^{14}$–$10^{16}$ Hz).

Loại cáp điện phổ biến nhất trong các hệ bus trường là đôi dây xoắn. Đối với các ứng dụng có yêu cầu cao về tốc độ truyền và độ bền với nhiễu thì cáp đồng trục là sự lựa chọn tốt hơn. Cáp quang cũng được sử dụng rộng rãi trong các ứng dụng có phạm vi địa lý rộng, môi trường xung quanh nhiễu mạnh hoặc dễ xâm thực, hoặc có yêu cầu cao về độ tin cậy cũng như tốc độ truyền dữ liệu.

<!-- PAGE pdf=119 book=104 -->
### 3.1.1 Đôi dây xoắn

Đôi dây xoắn (*Twisted Pair*) là một phát minh của A. Grahm Bell vào năm 1881 và từ đó trở thành phương tiện kinh điển trong công nghiệp điện thoại. Một đôi dây xoắn bao gồm hai sợi dây đồng được quấn cách ly ôm vào nhau. Tác dụng thứ nhất của việc quấn dây là trường điện từ của hai dây sẽ trung hòa lẫn nhau, như *Hình 3.2* minh họa, vì thế nhiễu xạ ra môi trường xung quanh cũng như tạp nhiễu do xuyên âm sẽ được giảm thiểu. Hiện tượng nhiễu xuyên âm (*crosstalk*) xuất hiện do sự giao thoa trường điện từ của chính hai dây dẫn. Khái niệm xuyên âm có nguồn gốc ở kỹ thuật điện thoại, chỉ sự chồng chéo làm méo tiếng nói do tác động qua lại giữa hai dây dẫn. Nếu kích thước, độ xoắn của đôi dây được thiết kế, tính toán phù hợp, trường điện từ do chúng gây ra sẽ tự triệt tiêu lẫn nhau và hầu như không làm ảnh hưởng tới chất lượng tín hiệu.

> **[HÌNH VẼ - Hình 3.2: Đôi dây xoắn và tác dụng trung hòa trường điện từ]**
> - **Loại hình:** Hình minh họa nguyên lý.
> - **Các thành phần & nhãn chữ trong hình:** Hai sợi dây dẫn được vẽ dạng hai đường cong hình sin lệch pha nhau, bắt chéo nhau nhiều lần (đôi dây xoắn). Phía trên mỗi đoạn xoắn có các cặp mũi tên cong biểu diễn đường sức trường điện từ của hai dây, hướng ngược chiều nhau. Không có nhãn chữ trong hình.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Do hai dây quấn ôm vào nhau, trường điện từ do hai dây sinh ra tại mỗi đoạn xoắn có chiều ngược nhau nên trung hòa (triệt tiêu) lẫn nhau, giảm nhiễu xạ ra môi trường và giảm nhiễu xuyên âm.

Trong các hệ thống truyền thông công nghiệp, đôi dây xoắn thường được sử dụng đi kèm với chuẩn RS-485. Che chắn đường truyền đối với RS-485 không phải bao giờ cũng bắt buộc, tùy theo đòi hỏi về chất lượng đường truyền và tính tương thích điện từ trong từng lĩnh vực ứng dụng khác nhau. Các lớp bọc lót, che chắn sẽ giảm tác động của nhiễu bên ngoài đến tín hiệu truyền dẫn, đồng thời hạn chế nhiễu xạ từ chính đường truyền ra môi trường xung quanh. Một cáp dẫn thường bao gồm nhiều đôi dây xoắn, trường hợp phổ biến là hai đôi dây. Cũng có chuẩn LAN như IEEE 802.12 qui định sử dụng bốn đôi dây. Tùy theo cách che chắn mà người ta phân biệt hai loại cáp dẫn: *Shielded Twisted Pair* (STP) và *Unshielded Twisted Pair* (UTP). Sự khác nhau giữa STP và UTP ở chỗ, ngoài vỏ bọc chung bên ngoài của cả cáp thì STP còn có thêm một lớp che chắn riêng cho từng đôi dây, như thấy trên *Hình 3.3*.

Điện trở đặc tính của STP và UTP thường là 120Ω. Đặc điểm của STP là khả năng chống tác động nhiễu từ bên ngoài cao hơn nhiều so với UTP, trong khi bản thân STP cũng tỏa ít nhiễu hơn ra môi trường xung quanh.

<!-- PAGE pdf=120 book=105 -->
Nhìn chung, đối với các hệ thống bus trường với chuẩn truyền dẫn RS-485 thì STP được sử dụng phổ biến nhất. Cũng chính vì khả năng kháng nhiễu tốt mà STP cho phép truyền với tốc độ tương đối cao (1..10Mbit/s).

> **[HÌNH VẼ - Hình 3.3: Hai kiểu cáp đôi dây xoắn - STP và UTP]**
> - **Loại hình:** Hình mặt cắt ngang cáp.
> - **Các thành phần & nhãn chữ trong hình:**
>   - `a) STP`: mặt cắt cáp có vỏ bọc chung bên ngoài; bên trong có hai đôi dây (4 lõi dây đen), mỗi đôi dây (2 lõi xếp dọc) được bao bởi một lớp che chắn riêng (hai vòng bao hình bầu dục riêng biệt).
>   - `b) UTP`: mặt cắt cáp chỉ có vỏ bọc chung bên ngoài; bên trong có 4 lõi dây (hai đôi dây) không có lớp che chắn riêng cho từng đôi.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Khác biệt giữa STP và UTP: ngoài vỏ bọc chung của cả cáp, STP còn có thêm lớp che chắn riêng cho từng đôi dây; UTP không có.

Tùy theo chất lượng của cáp truyền, chiều dài dây dẫn tối đa không dùng bộ lặp có thể tới 3000m. Tuy nhiên, một phương thức truyền không cho phép đạt được cả tốc độ truyền tối đa và chiều dài tối đa cùng một lúc. Ví dụ, để đạt được tốc độ truyền tối đa thì chiều dài dây dẫn không được lớn hơn 100m. Bảng 3.1 liệt kê một số kiểu cáp theo qui chuẩn AWG (*American Wire Gauge*).

**Bảng 3.1: Một số kiểu cáp STP theo qui chuẩn AWG**

| AWG | 28 | 26 | 24 | 22 | 20 |
|---|---|---|---|---|---|
| Tiết diện dây (mm²) | 0.08 | 0.13 | 0.2 | 0.32 | 0.50 |
| Đường kính dây (mm) | 0.32 | 0.40 | 0.51 | 0.64 | 0.80 |
| Điện trở ΔR (Ω/m) | 0.436 | 0.280 | 0.178 | 0.106 | 0.070 |

Chất lượng truyền của STP tốt hơn luôn đi đôi với giá thành cao hơn. Vì vậy ở khoảng cách truyền dẫn ngắn hoặc trong các điều kiện ít có tác động nhiễu bên ngoài, UTP cũng được sử dụng. Do dải tần bị hạn chế và nhạy cảm với nhiễu, tốc độ truyền sử dụng UTP trong các hệ thống mạng truyền thông công nghiệp thường bị hạn chế ở mức 167 kbit/s, cũng như chiều dài đường truyền tối đa không dùng bộ lặp là 200m.

Tuy tốc độ truyền của các loại cáp đôi dây xoắn không cao lắm, nhưng ưu điểm của nó là giá thành hợp lý và dễ lắp đặt, nối dây. Vì vậy ứng dụng chủ yếu của chúng là ở cấp trường, có thể sử dụng trong hầu hết các hệ thống bus trường. Trên *Hình 3.4* là một ví dụ cáp đôi dây xoắn kiểu STP, sản phẩm của hãng Siemens được dùng trong mạng MPI và PROFIBUS. Tốc độ truyền tối đa cho phép ở đây là 12MBit/s.

<!-- PAGE pdf=121 book=106 -->
> **[HÌNH VẼ - Hình 3.4: Cáp đôi dây xoắn STP (Siemens)]**
> - **Loại hình:** Ảnh chụp sản phẩm cáp.
> - **Các thành phần & nhãn chữ trong hình:** Một đoạn cáp tròn màu sáng (vỏ bọc ngoài), đầu cáp được tuốt để lộ lớp lưới che chắn kim loại và các lõi dây bên trong. Trên vỏ cáp in chữ `SIEMENS SINEC L2 6XV 1830-0 AH-10` (chữ in nghiêng theo thân cáp, có thể đọc không hoàn toàn rõ).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Ví dụ cáp đôi dây xoắn kiểu STP của hãng Siemens dùng trong mạng MPI và PROFIBUS (SINEC L2), tốc độ truyền tối đa cho phép 12MBit/s.

Đến nay, cáp đôi dây xoắn cũng được thiết kế, chế tạo với nhiều cải tiến khác nhau. Tùy theo kiểu cách và chất lượng của sản phẩm, người ta cũng chia thành các hạng từ 1-5. Loại cáp dùng trong công nghiệp điện thoại hoặc trong mạng thường thuộc hạng 3, cho phép truyền tới tốc độ 12Mbit/s. Hạng 5 cho phép truyền tới tốc độ 100Mbit/s, được dùng trong Fast Ethernet (100BASE-TX). Chuẩn IEC 61158 cũng đưa ra 4 loại đôi dây xoắn xếp hạng từ A tới D với chất lượng cao nhất thuộc hạng A.

### 3.1.2 Cáp đồng trục

Một loại cáp truyền thông dụng khác là cáp đồng trục (*coaxial cable* hay *coax*). Như trên *Hình 3.5* minh họa, một cáp đồng trục bao gồm một dây lõi bên trong và một dây (kiểu ống) bao bọc phía ngoài, được ngăn cách bởi một lớp cách ly (điện môi). Cũng như đôi dây xoắn, chất liệu được sử dụng cho dây dẫn ở đây là đồng. Lớp cách ly thường là polyethylen (PE), trong khi vỏ bọc là nhựa PVC.

> **[HÌNH VẼ - Hình 3.5: Cấu tạo cáp đồng trục]**
> - **Loại hình:** Hình mặt cắt ngang cáp.
> - **Các thành phần & nhãn chữ trong hình:** Các lớp đồng tâm từ ngoài vào trong:
>   - `Vỏ bọc (PVC)` – vòng ngoài cùng.
>   - `Lớp dẫn ngoài (Cu)` – vòng dẫn điện dạng ống bằng đồng.
>   - `Lớp cách ly (PE)` – lớp điện môi (vùng chấm xám) giữa lõi và lớp dẫn ngoài.
>   - `Dây dẫn lõi (Cu)` – chấm đen ở tâm.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Dây lõi đồng ở tâm, được ngăn cách với lớp dẫn ngoài (ống đồng) bởi lớp cách ly polyethylen; toàn bộ được bọc bởi vỏ PVC.

Cáp đồng trục thích hợp cho cả truyền tín hiệu tương tự và tín hiệu số. Người ta phân biệt hai loại cáp đồng trục là cáp dải cơ sở (*baseband coax*) và cáp dải rộng (*broadband coax*). Loại thứ nhất có trở đặc tính là 50Ω, được sử dụng rộng rãi trong truyền dữ liệu, trong khi loại thứ hai có trở đặc tính 75Ω, thường được sử dụng là môi trường truyền tín hiệu tương tự.

<!-- PAGE pdf=122 book=107 -->
Phạm vi ứng dụng cổ điển của cáp đồng trục chính là trong các hệ thống cáp truyền hình.

Nhờ cấu trúc đặc biệt cũng như tác dụng của lớp dẫn ngoài, các điện trường và từ trường được giữ gần như hoàn toàn bên trong một cáp đồng trục. Chính vì vậy hiện tượng xuyên âm không đáng kể so với ở cáp đôi dây xoắn. Bên cạnh đó, hiệu ứng bề mặt⁵ cũng làm giảm sự tổn hao trên đường truyền khi sử dụng cáp truyền có đường kính lớn. *Hình 3.6* biểu thị sự suy giảm đường truyền giữa cáp đồng trục so sánh với đôi dây xoắn. Về đặc tính động học, cáp đồng trục có dải tần lớn hơn đôi dây xoắn nên việc tăng tần số nhịp để nâng tốc độ truyền cũng dễ thực hiện hơn. Tốc độ truyền tối đa cho phép có thể tới 1-2 Gbit/s. Với tốc độ thấp, khoảng cách truyền có thể tới vài nghìn mét mà không cần bộ lặp. Tuy nhiên, bên cạnh giá thành cao hơn đôi dây xoắn thì việc lắp đặt, đấu dây phức tạp cũng là một nhược điểm của chúng. Vì vậy trong truyền thông công nghiệp, cáp đồng trục chủ yếu được dùng ở các cấp trên (bus hệ thống, bus xí nghiệp) như ControlNet và Ethernet.

> **[HÌNH VẼ - Hình 3.6: Suy giảm đường truyền của đôi dây xoắn và cáp đồng trục]**
> - **Loại hình:** Đồ thị (trục log-log).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Trục tung: `Suy giảm (dB/100m)`, thang logarit với các mốc `1`, `10`, `100`.
>   - Trục hoành: `Tần số (MHz)`, thang logarit với các mốc `1`, `10`, `100`, `1000`.
>   - Chú giải: `STP` (đường đậm), `Coax` (đường mảnh).
>   - Đường `STP`: từ khoảng 3 dB/100m tại 1 MHz, khoảng 10 dB/100m tại 10 MHz, tới khoảng 30 dB/100m tại 100 MHz.
>   - Đường `Coax`: từ khoảng 1,4 dB/100m tại 1 MHz, khoảng 5 dB/100m tại 10 MHz, khoảng 17 dB/100m tại 100 MHz, tới khoảng 40 dB/100m tại khoảng 500 MHz.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Suy giảm của cả hai loại cáp tăng theo tần số (gần tuyến tính trên thang log-log); ở cùng một tần số, suy giảm của cáp đồng trục (Coax) thấp hơn đáng kể so với đôi dây xoắn STP, và cáp đồng trục dùng được tới dải tần cao hơn.

### 3.1.3 Cáp quang

Cáp quang được sử dụng trong các lĩnh vực ứng dụng đòi hỏi tốc độ truyền tải rất cao, phạm vi truyền dẫn lớn hoặc trong các môi trường làm việc chịu tác động mạnh của nhiễu. Với kỹ thuật tiên tiến hiện nay, các loại

---

⁵ Ở các tần số cao, dòng điện tập trung chủ yếu ở bề mặt của dây dẫn.

<!-- PAGE pdf=123 book=108 -->
cáp quang có thể đạt tới tốc độ truyền 20Gbit/s. Các hệ thống được lắp đặt thông thường có tốc độ truyền khoảng vài Gbit/s. Sự suy giảm tín hiệu ở đây rất nhỏ, vì vậy chiều dài cáp dẫn có thể tới hàng chục, thậm chí hàng trăm kilomét mà không cần một bộ lặp hay một bộ khuếch đại tín hiệu.

Một ưu điểm lớn của cáp quang là tính năng kháng nhiễu cũng như tính tương thích điện-từ. Cáp quang không chịu tác động của nhiễu ngoại cảnh như trường điện từ, sóng vô tuyến. Ngược lại, bản thân cáp quang cũng hầu như không bức xạ nhiễu ra môi trường xung quanh, vì thế không ảnh hưởng tới hoạt động của các thiết bị khác. Bên cạnh đó, sử dụng cáp quang cũng nâng cao độ bảo mật của thông tin được truyền. Thực tế rất khó có thể gắn bí mật các thiết bị nghe trộm đường truyền mà không gây ra sụt giảm tín hiệu một cách đột ngột. Với các thiết bị kỹ thuật đặc biệt người ta có thể dễ dàng xác định được vị trí bị can thiệp.

Nguyên tắc làm việc của cáp quang dựa trên hiện tượng phản xạ toàn phần của ánh sáng tại bề mặt tiếp xúc giữa hai vật liệu có hệ số khúc xạ $n_1$ và $n_2$ khác nhau thỏa mãn điều kiện:

$$\alpha \geq \arctan\left(\frac{n_1}{n_2}\right)$$

với $\alpha$ là góc lệch của tia ánh sáng tới so với đường trực giao, như *Hình 3.7* minh họa. Thông thường $n_1$ được chọn lớn hơn $n_2$ khoảng 1%.

> **[HÌNH VẼ - Hình 3.7: Nguyên tắc phản xạ toàn phần ($n_1 > n_2$)]**
> - **Loại hình:** Hình minh họa nguyên lý quang học.
> - **Các thành phần & nhãn chữ trong hình:** Hai miền vật liệu: phía trên là môi trường `n₁` (nền trắng), phía dưới là môi trường `n₂` (nền chấm xám). Một đường nét đứt thẳng đứng là đường trực giao (pháp tuyến) với mặt tiếp xúc. Tia sáng tới từ trên bên trái đi xuống chạm mặt tiếp xúc, góc giữa tia tới và đường trực giao ký hiệu `α`; tia phản xạ đi lên phía trên bên phải (có mũi tên), không đi vào môi trường `n₂`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Khi góc lệch α đủ lớn ($\alpha \geq \arctan(n_1/n_2)$) và $n_1 > n_2$, tia sáng bị phản xạ toàn phần tại mặt tiếp xúc, giữ ánh sáng trong môi trường $n_1$.

Một sợi cáp quang bao gồm một sợi lõi, một lớp bọc và một lớp vỏ bảo vệ. Sợi lõi cũng như lớp bọc có thể được làm bằng thủy tinh hoặc chất dẻo trong suốt. Một tia ánh sáng với góc lệch φ so với chiều dọc cáp dẫn - tính theo công thức sau - sẽ được nắn đi theo một đường rích rắc đều đặn:

$$\sin\varphi = \sqrt{n_1^2 - n_2^2}$$

Nguyên tắc làm việc của cáp quang được minh họa trên *Hình 3.8*.

<!-- PAGE pdf=124 book=109 -->
> **[HÌNH VẼ - Hình 3.8: Nguyên tắc làm việc của cáp quang]**
> - **Loại hình:** Hình minh họa nguyên lý (hình phối cảnh một đoạn sợi quang hình trụ).
> - **Các thành phần & nhãn chữ trong hình:** Hình trụ sợi quang với mặt cắt đầu sợi gồm hai vòng tròn đồng tâm: lõi trong có hệ số khúc xạ `n₁`, lớp bọc ngoài có hệ số khúc xạ `n₂`. Đường trục nét chấm gạch chạy dọc tâm sợi. Ở đầu vào bên trái, tia sáng đi vào với góc `φ` so với trục (chiều dọc cáp dẫn). Bên trong, tia sáng đi theo đường rích rắc (zigzag), phản xạ qua lại tại mặt tiếp xúc lõi–lớp bọc, cắt trục tại nhiều điểm (có các mũi tên chỉ hướng truyền từ trái sang phải).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Tia sáng đưa vào với góc lệch φ thỏa mãn $\sin\varphi = \sqrt{n_1^2 - n_2^2}$ sẽ bị phản xạ toàn phần liên tiếp tại mặt tiếp xúc lõi ($n_1$) và lớp bọc ($n_2$), được nắn đi theo đường rích rắc đều đặn dọc theo sợi cáp.

Tỉ lệ của các hệ số khúc xạ cũng như đường kính của sợi lõi và lớp bọc ảnh hưởng tới đặc tính đường đi của tia ánh sáng. Người ta phân loại cáp quang sợi thủy tinh thành hai nhóm chính sau:

- *Sợi đa chế độ (Multimode Fiber, MMF)*: Sợi quang nhiều kiểu sóng, tín hiệu truyền đi là các tia laser có tần số không thuần nhất. Các LED được sử dụng trong các bộ phát. Hiện tượng tán xạ gây khó khăn trong việc nâng cao tốc độ truyền và chiều dài cáp dẫn. Khả năng truyền hạn chế trong phạm vi Gbit/s * km.
- *Sợi đơn chế độ (Single-Mode Fiber, SMF)*: Sợi quang một kiểu sóng, tín hiệu truyền đi là các tia laser có tần số thuần nhất. Các điôt laze được sử dụng trong các bộ phát. Tốc độ truyền có thể đạt tới hàng trăm Gbit/s ở khoảng cách 1km.

Nhóm thứ nhất cũng được chia tiếp thành hai loại: Sợi có hệ số bước (*Step Index Fiber*) và sợi có hệ số dốc (*Gradient Index Fiber*). Bảng 3.2 tóm tắt một số đặc tính và thông số tiêu biểu của ba loại cáp quang này.

Bên cạnh sợi thủy tinh, một số loại sợi chất dẻo cũng được sử dụng tương đối rộng rãi. Sợi chất dẻo cho phép truyền với tốc độ thấp (khoảng vài chục tới vài trăm Mbit/s) và khoảng cách truyền ngắn (tối đa 80m), nhưng giá thành thấp và lắp đặt dễ dàng hơn nhiều.

Trên *Hình 3.9* là hình ảnh một ví dụ sản phẩm cáp sợi thủy tinh công nghiệp loại duplex. Thông thường, mỗi kênh thu hoặc phát sử dụng một sợi riêng biệt, vì thế để có thể truyền tín hiệu theo hai chiều mỗi cáp cần có hai lõi sợi bên trong. Lưu ý rằng, cáp quang chỉ hỗ trợ phương pháp liên kết điểm-điểm, vì thế các cấu trúc mạng được sử dụng phổ biến là hình sao hoặc cấu trúc vòng (tích cực).

<!-- PAGE pdf=125 book=110 -->
**Bảng 3.2: Các loại sợi thủy tinh**

| | Sợi đa chế độ – Hệ số bước | Sợi đa chế độ – Hệ số dốc | Sợi đơn chế độ |
|---|---|---|---|
| Đường đặc tính của hệ số khúc xạ | (hình: đặc tính dạng bậc thang – hệ số khúc xạ không đổi trong lõi rộng, nhảy bậc tại biên lõi/lớp bọc) | (hình: đặc tính dạng cong – hệ số khúc xạ giảm dần từ tâm lõi ra ngoài theo đường cong parabol) | (hình: đặc tính dạng bậc thang với lõi rất hẹp – bậc nhô ra hẹp ở tâm) |
| Đường đi của tia sáng | (hình: tia sáng đi rích rắc, phản xạ gấp khúc tại biên lõi, nhiều đường khác nhau) | (hình: tia sáng đi theo các đường cong hình sin uốn lượn mềm quanh trục) | (hình: tia sáng đi thẳng dọc theo trục trong lõi hẹp) |
| Đường kính trong / Đường kính ngoài | 50 μm / 250 μm | (trống) / 125 μm | 9 μm / 125 μm |
| Độ suy giảm 1dB/100m ở tần số | 100 MHz | 1GHz | 100GHz |
| Bộ phát / bộ thu | LED / Điôt PIN hoặc APD¹ | LED / Điôt PIN hoặc APD¹ | Điôt laze / APD |
| Tốc độ truyền * Khoảng cách | ~ 1Gbit/s * km | ~ 1Gbit/s * km | ~ 100Gbit/s * km |
| Giá thành | Cao | Cao | Thấp |

Ghi chú bố cục bảng: hai cột "Hệ số bước" và "Hệ số dốc" nằm dưới tiêu đề chung "Sợi đa chế độ"; các ô "LED / Điôt PIN hoặc APD¹", "~ 1Gbit/s * km" và "Cao" là ô gộp chung cho cả hai cột sợi đa chế độ.

¹ LED: *Light-emitting Diode*, APD: *Avalanche Photodiode*

> **[HÌNH VẼ - Hình 3.9: Ví dụ một sản phẩm cáp sợi thủy tinh]**
> - **Loại hình:** Ảnh chụp sản phẩm cáp.
> - **Các thành phần & nhãn chữ trong hình:** Một cáp quang công nghiệp loại duplex màu đen, gồm hai nhánh cáp song song dính liền (vỏ bọc ngoài dạng số 8 dẹt). Đầu cáp được tuốt để lộ các lớp bên trong: vỏ bọc, lớp sợi gia cường (dạng sợi tơ) và hai lõi sợi quang riêng biệt. Không có nhãn chữ trong hình.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Cáp có hai lõi sợi, mỗi kênh thu hoặc phát dùng một sợi riêng biệt để truyền tín hiệu theo hai chiều (duplex).

<!-- PAGE pdf=126 book=111 -->
### 3.1.4 Vô tuyến

Trong một số lĩnh vực ứng dụng không thể sử dụng cáp truyền, hoặc với chi phí cho lắp đặt rất cao - ví dụ trong công nghiệp khai thác dầu khí trên biển hoặc trong lĩnh vực theo dõi khí tượng thủy văn - các phương pháp truyền vô tuyến đóng vai trò quan trọng. Trong những năm gần đây, phương pháp truyền dữ liệu trên các phương tiện vô tuyến được ứng dụng ngày càng rộng rãi, nhờ sự có mặt của các công nghệ hiện đại, dễ sử dụng và tin cậy.

Một trong các vấn đề của việc truyền dữ liệu qua vi sóng là phải sử dụng một tần số thích hợp, được phép của các cơ quan hữu quan để tránh gây nhiễu đối với các hệ thống khác. Ở nhiều nước, sự nới lỏng trong các qui định cấp phép tạo điều kiện dễ dàng cho việc trang bị và đưa vào sử dụng các thiết bị. Giá thành tổng thể cho một hệ thống - kể cả chi phí cho trang thiết bị và bảo trì hệ thống - có thể thấp hơn rất nhiều so với chi phí cho cáp dẫn.

Hai phương tiện chính được sử dụng rộng rãi là vi sóng mặt đất và vi sóng qua vệ tinh. Đối với vi sóng mặt đất, có thể sử dụng các dịch vụ công cộng hoặc tự lắp đặt hệ thống riêng.

Các hệ thống truyền dẫn mặt đất riêng có thể xây dựng trên cơ sở hàng loạt các thiết bị tương tự và kỹ thuật số, phục vụ các nhu cầu ứng dụng khác nhau, cần trao đổi dữ liệu theo một chiều hoặc cả hai chiều. Phạm vi phủ sóng có thể từ vài mét cho tới hàng chục kilômét. Giá thành cũng rất khác nhau, từ các hệ thống đơn giản, rẻ tiền với giao tiếp đơn kênh, một chiều cho đến các hệ thống rất đắt cho phép sử dụng nhiều kênh và liên lạc hai chiều cùng một lúc. Một số hệ thống đơn giản được sử dụng không cần giấy phép.

Các hệ thống dịch vụ công cộng mặt đất cũng rất đa dạng như mạng dịch vụ tích hợp kỹ thuật số (ISDN), mạng điện thoại di động (GSM, AMPS, UTSM), đài phát di động công cộng (MPT1327, TETRA), các sóng phát thanh và truyền hình. Bên cạnh chi phí mua sắm hoặc thuê các trang thiết bị thì giá thành tổng thể bao gồm cả tiền thuê bao và phí sử dụng tính theo thời gian. Vì vậy, mặc dù đầu tư ban đầu không cao, song chi phí cho vận hành lại có thể rất lớn.

Sử dụng vệ tinh (Eutelsat, Intelsat, Inmarsat, Panamsat, Orbcomm) phù hợp với các ứng dụng đòi hỏi liên lạc ở khoảng cách lớn, nhưng có thể không liên tục. Truyền dẫn qua vệ tinh có thể đòi hỏi đầu tư cho thuê bao

<!-- PAGE pdf=127 book=112 -->
tương đối lớn, phụ thuộc vào hợp đồng sử dụng và chất lượng dịch vụ, tuy nhiên trong nhiều trường hợp thì đây là sự lựa chọn duy nhất.

## 3.2 Giao diện mạng

Giao diện mạng là một thành phần ghép nối phần chính của một thiết bị với môi trường truyền thông, trong đó cả phần cứng và phần mềm đều có vai trò nhất định. Thực chất, các thành phần giao diện mạng chính là cốt lõi của một hệ thống truyền thông. Một thành phần giao diện mạng có thể được thực hiện độc lập, hoặc tích hợp với thiết bị. Card giao diện mạng cho máy tính cá nhân, module xử lý truyền thông cho PLC hoặc module giao diện mạng cho các thiết bị vào/ra phân tán là một vài ví dụ cho các thành phần giao diện mạng độc lập. Không kể máy tính cá nhân thì đa số các nhà sản xuất cũng cung cấp các họ thiết bị có tích hợp giao diện mạng. Ví dụ, để hỗ trợ cấu trúc ghép nối vào ra phân tán, rất nhiều loại PLC được tích hợp giao diện bus trường (PROFIBUS-DP, DeviceNet,...) sẵn trong CPU. Các hình thức thực hiện phần cứng giao diện mạng cho các thiết bị cụ thể (PC, PLC, I/O,...) được giới thiệu chi tiết dưới đây. Chi tiết về các thành phần phần mềm giao diện mạng sẽ được trình bày trong mục 3.3.

### 3.2.1 Cấu trúc giao diện mạng

Một giao diện mạng bao gồm các thành phần xử lý giao thức truyền thông (phần cứng và phần mềm) và các thành phần thích ứng cho thiết bị được nối mạng. *Hình 3.10* mô tả phạm vi thực hiện chức năng có thể thực hiện được do các thành phần giao diện mạng đối chiếu với mô hình OSI.

Lưu ý rằng, nhiều khi ta không thể định nghĩa ranh giới rõ ràng giữa phần cứng và phần mềm. Phạm vi chức năng của các thành phần này có thể giao nhau. Phần cứng thực hiện chức năng của lớp vật lý và có thể một phần hoặc toàn bộ chức năng của các lớp liên kết dữ liệu và lớp mạng. Phạm vi chức năng của phần mềm là xử lý giao thức, có thể từ lớp liên kết dữ liệu cho tới lớp ứng dụng. Tuy nhiên, vì các lý do về tính năng thời gian trong vấn đề tạo xung nhịp, đồng bộ nhịp, trích mẫu tín hiệu và mã hóa bít, lớp vật lý bắt buộc phải do các vi mạch cứng đảm nhiệm. Phần mềm có thể thực hiện dưới dạng phần dẻo (*firmware*) đổ cứng trong vi xử lý, phần mềm giao thức tích hợp trong hệ điều hành (hiểu với nghĩa rộng) hoặc dưới dạng các hàm thư viện được gọi trong chương trình ứng dụng.

<!-- PAGE pdf=128 book=113 -->
> **[HÌNH VẼ - Hình 3.10: Phạm vi chức năng của các thành phần giao diện mạng]**
> - **Loại hình:** Mô hình lớp OSI đối chiếu với các thành phần thực hiện.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Cột trái, tiêu đề `Mô hình OSI`: 7 lớp từ trên xuống: `Lớp ứng dụng`, `Lớp biểu diễn dữ liệu`, `Lớp kiểm soát nối`, `Lớp vận chuyển`, `Lớp mạng`, `Lớp liên kết dữ liệu`, `Lớp vật lý`.
>   - Cột phải, tiêu đề `Thành phần thực hiện`: các mũi tên hai đầu thẳng đứng biểu thị phạm vi:
>     - `Phần cứng`: từ `Lớp vật lý` lên tới `Lớp mạng`.
>     - `Phần mềm`: từ `Lớp liên kết dữ liệu` lên tới `Lớp ứng dụng`.
>     - `Chương trình ứng dụng`: từ `Lớp ứng dụng` xuống tới khoảng `Lớp vận chuyển`.
>     - `Hệ điều hành`: từ khoảng `Lớp vận chuyển` xuống tới `Lớp liên kết dữ liệu`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Phần cứng đảm nhiệm lớp vật lý (bắt buộc) và có thể một phần hoặc toàn bộ lớp liên kết dữ liệu và lớp mạng; phần mềm xử lý giao thức từ lớp liên kết dữ liệu tới lớp ứng dụng, trong đó phần thuộc hệ điều hành bao các lớp liên kết dữ liệu – vận chuyển, phần thuộc chương trình ứng dụng bao các lớp trên (vận chuyển – ứng dụng). Phạm vi phần cứng và phần mềm giao nhau ở lớp liên kết dữ liệu và lớp mạng.

*Hình 3.11* mô tả một cấu trúc tiêu biểu phần cứng ghép nối bus trường cho các thiết bị, sử dụng chủ yếu các vi mạch tích hợp cao. Phần cứng này có thể thực hiện dưới dạng một bảng mạch riêng để có thể ghép bổ sung, hoặc tích hợp sẵn trong bảng mạch của thiết bị.

Chức năng xử lý giao thức truyền thông có thể được thực hiện bằng một bộ vi xử lý thông dụng kết hợp với vi mạch thu phát không đồng bộ đa năng UART (*Universal Asynchronous Receiver/Transmitter*). Vi mạch UART thực hiện việc chuyển đổi các dữ liệu song song từ vi xử lý sang một dãy bit nối tiếp. Phần mềm xử lý giao thức được lưu trữ trong bộ nhớ EPROM/EEPROM hoặc Flash-ROM. Phương pháp này có nhược điểm là tính năng thời gian xử lý truyền thông rất khó xác định và kiểm nghiệm một cách chính xác. Bên cạnh đó chi phí cho thiết kế, phát triển, thử nghiệm và chứng nhận hợp chuẩn phần mềm xử lý giao thức cho một loại vi xử lý cụ thể có thể rất lớn.

Để khắc phục các vấn đề trên đây, nhiều công ty cho sản xuất hàng loạt các vi mạch chuyên dụng cho một loại bus, được gọi là ASIC (*Application Specific Integrated Circuit*), đa dạng về chất lượng, hiệu năng và giá thành. Một số ASIC thậm chí còn được tích hợp sẵn một số phần mềm ứng dụng như các thuật toán điều khiển, chức năng tiền xử lý tín hiệu và chức năng tự chẩn đoán. Nhờ đó, việc phân tán các chức năng tự động hóa

<!-- PAGE pdf=129 book=114 -->
xuống các thiết bị trường được nối mạng không những giảm tải cho máy tính điều khiển cấp trên, mà còn cải thiện tính năng thời gian thực của hệ thống.

> **[HÌNH VẼ - Hình 3.11: Cấu trúc tiêu biểu một bảng mạch giao diện bus]**
> - **Loại hình:** Sơ đồ khối phần cứng.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Phía trên ngoài bảng mạch: `Bus` (mũi tên hai chiều nối vào bảng mạch).
>   - Chuỗi khối ở cột giữa, từ trên xuống: `Giắc cắm` → `Bộ thu phát (Ví dụ RS-485)` → `Cách ly` → `UART` → `Vi xử lý (Xử lý giao thức)` → `Giao diện với vi mạch thiết bị hoặc IO-Driver`.
>   - Phía dưới ngoài bảng mạch: `Vi mạch thiết bị` (mũi tên hai chiều nối với khối `Giao diện với vi mạch thiết bị hoặc IO-Driver`).
>   - Bên trái: `EPROM/ EEPROM/ Flash` (mũi tên hai chiều nối với `Vi xử lý`) và `RAM` (mũi tên hai chiều chéo nối với `Vi xử lý`).
>   - Bên phải: `Nguồn` (có hai đường vào từ bên ngoài: `Ví dụ +24VDC` và `Đất`), `Timer, Watchdog`, `Giao diện sử dụng (Công tắc, jumper, LED)`.
>   - Khung nét đứt `Vi mạch chuyên dụng (ASIC)` bao các khối: `UART`, `Vi xử lý (Xử lý giao thức)`, `EPROM/ EEPROM/ Flash`, `RAM`, `Giao diện với vi mạch thiết bị hoặc IO-Driver`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Các khối ở cột giữa nối tiếp nhau bằng mũi tên hai chiều theo thứ tự từ Bus xuống Vi mạch thiết bị: Giắc cắm – Bộ thu phát – Cách ly – UART – Vi xử lý – Giao diện IO-Driver. Khối `Nguồn` cấp nguồn (đường dây đơn) cho Bộ thu phát, Cách ly, UART, Vi xử lý, Giao diện IO-Driver, EPROM/EEPROM/Flash và RAM; khối Cách ly tách phần phía đường truyền (Bộ thu phát, Giắc cắm) với phần xử lý. `Timer, Watchdog` nối vào vi xử lý; `Giao diện sử dụng` nối vào khu vực giao diện IO-Driver. Phần xử lý giao thức (UART, vi xử lý, bộ nhớ, giao diện thiết bị) có thể được tích hợp trong một vi mạch chuyên dụng ASIC.

Tuy nhiên, thông thường các bảng mạch vi điện tử "cứng" không đảm nhiệm toàn bộ chức năng xử lý giao thức truyền thông, mà chỉ thực hiện dịch vụ thuộc các lớp dưới trong mô hình OSI, còn các phần trên thuộc trách nhiệm của phần mềm thư viện hoặc phần mềm ứng dụng. Trong một số hệ thống bus hoặc trong một số sản phẩm, nhà sản xuất tạo điều kiện cho người sử dụng tự lựa chọn một trong nhiều khả năng.

Hầu hết các mạch giao diện bus đều thực hiện cách ly với đường truyền để tránh gây ảnh hưởng lẫn nhau. Ngoài ra, cần một bộ cung cấp nguồn nuôi trong trường hợp đường truyền tín hiệu không đồng tải nguồn. Đa số

<!-- PAGE pdf=130 book=115 -->
các thành phần ghép nối cũng cho phép thay đổi chế độ làm việc hoặc tham số qua các công tắc, jumper và hiển thị trạng thái qua các đèn LED.

### 3.2.2 Ghép nối PLC

Để ghép nối PLC trong một hệ thống mạng, ví dụ bus trường hoặc bus hệ thống, có thể sử dụng các module truyền thông riêng biệt hoặc trực tiếp các CPU có tích hợp giao diện mạng.

#### Module giao diện mạng

Đối với các PLC có cấu trúc kiểu linh hoạt, mỗi thành phần hệ thống như nguồn (PS), bộ xử lý trung tâm (CPU) và các vào/ra (I/O) đều được thực hiện bởi một module riêng biệt, mỗi module chiếm một khe cắm (slot) trên giá đỡ. Việc giao tiếp giữa CPU và các module khác được thực hiện thông qua một bus nội bộ đặt trên giá đỡ (*backplane bus*), theo chế độ truyền dữ liệu song song. Khi đó, phương pháp được dùng rộng rãi nhất để nối mạng là bổ sung thêm một module giao diện (*interface module*, IM) riêng biệt, tương tự như việc ghép nối các module vào/ra. Các module giao diện mạng nhiều khi cũng được gọi là bộ xử lý truyền thông (*communication processor*, CP), module giao diện truyền thông (*communication interface module*, CIM) hoặc ngắn gọn hơn nữa là module truyền thông (*communication module*, CM). Trong hầu hết các trường hợp, các module giao diện này cũng phải do chính nhà sản xuất PLC cung cấp.

*Hình 3.12* mô tả phương pháp sử dụng hai module giao diện riêng biệt để ghép nối một PLC với hai cấp mạng khác nhau. Bus trường (ví dụ PROFIBUS-DP) ghép nối PLC với các thiết bị vào/ra phân tán và các thiết bị trường khác. Bus hệ thống (ví dụ Ethernet) ghép nối các PLC với nhau và với các máy tính điều khiển giám sát và vận hành. Lưu ý rằng, ở đây mỗi module giao diện chính là một trạm và có một địa chỉ riêng trong mạng của nó.

Tùy theo thiết kế của các sản phẩm khác nhau cũng như tùy theo loại mạng cụ thể mà trên các module giao diện có các đèn hiển thị trạng thái, các công tắc đặt địa chỉ, đặt chế độ, các cổng nối cáp truyền, v.v... Trên *Hình 3.13* là một vài ví dụ sơ đồ mặt các module giao diện mạng TOSLINE cho ghép nối các PLC họ PROSEC T3 của Toshiba.

<!-- PAGE pdf=131 book=116 -->
> **[HÌNH VẼ - Hình 3.12: Giao diện bus cho PLC với module truyền thông]**
> - **Loại hình:** Sơ đồ cấu trúc ghép nối (PLC với hai module giao diện mạng)
> - **Các thành phần & nhãn chữ trong hình:**
>   - Đường bus phía trên: "Bus hệ thống (VD: Ethernet)".
>   - Khối "PLC" gồm các module xếp cạnh nhau từ trái sang phải: `PS`, `CPU`, `IM`, `IM`, `DI`, `DO`, `AI`, `AO`.
>   - Đường bus phía dưới: "Bus trường (VD: Profibus-DP)".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Module `IM` thứ nhất nối lên bus hệ thống (Ethernet); module `IM` thứ hai nối xuống bus trường (Profibus-DP). PLC được ghép nối với hai cấp bus khác nhau thông qua các module giao diện (IM) tách rời, cắm trên rack cùng với nguồn (PS), CPU và các module vào/ra số (DI, DO) và tương tự (AI, AO).

> **[HÌNH VẼ - Hình 3.13: Ví dụ sơ đồ bề mặt các module giao diện mạng]**
> - **Loại hình:** Sơ đồ mặt trước module (3 module giao diện mạng)
> - **Các thành phần & nhãn chữ trong hình:**
>   - Ba module: "SN 321 (Cáp đồng trục)", "SN322 (Cáp quang)", "SN 323 (Cáp đồng trục/cáp quang)".
>   - Trên mỗi module (từ trên xuống): nhãn tên module (`SN321` / `SN322` / `SN323`); 4 LED `STN`, `ONL`, `SCAN`, `STN` — chú thích "LEDs trạng thái"; nút `RESET` — chú thích "Công tắc reset"; hai công tắc `STNH`, `STNL` — chú thích "Công tắc đặt địa chỉ trạm"; cổng `LOADER` — chú thích "Cổng nạp".
>   - SN321: cổng `COAX` — chú thích "Cổng nối cáp truyền (cáp đồng trục)"; công tắc `TERM`/`GND` — chú thích "Công tắc trở đầu cuối, nối đất".
>   - SN322: bốn cổng quang `OT1`, `OR1`, `OT2`, `OR2` — chú thích "Cổng nối cáp truyền (cáp quang)".
>   - SN323: cổng `COAX` — chú thích "Cổng nối cáp truyền (cáp đồng trục)"; công tắc `TERM`/`GND`; hai cổng quang `OT1`, `OR1` (cáp quang).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Các module có chung phần LED trạng thái, công tắc reset, công tắc đặt địa chỉ trạm và cổng nạp; khác nhau ở cổng nối cáp truyền: SN321 chỉ dùng cáp đồng trục, SN322 chỉ dùng cáp quang (2 cặp phát/thu OT/OR), SN323 kết hợp cả cáp đồng trục và cáp quang (1 cặp OT1/OR1).

#### CPU tích hợp giao diện mạng

Bên cạnh phương pháp thực hiện thành phần giao diện mạng của một thiết bị dưới dạng một module tách rời, có một bộ vi xử lý riêng như giới thiệu trên đây thì một giải pháp kinh tế cho các thiết bị điều khiển khả trình là lợi dụng chính CPU cho việc xử lý truyền thông. Các vi mạch giao diện mạng cũng như phần mềm xử lý giao thức được tích hợp sẵn trong CPU. Phương pháp này thích hợp cho cả các PLC có cấu trúc module và cấu trúc gọn nhẹ. *Hình 3.14* minh họa việc ghép nối bus trường cho PLC bằng giải pháp sử dụng một loại CPU thích hợp, ví dụ có sẵn một cổng PROFIBUS-DP.

<!-- PAGE pdf=132 book=117 -->
> **[HÌNH VẼ - Hình 3.14: Sử dụng CPU tích hợp giao diện PROFIBUS-DP]**
> - **Loại hình:** Sơ đồ cấu trúc ghép nối (PLC với bus trường)
> - **Các thành phần & nhãn chữ trong hình:**
>   - Khối "PLC" gồm các module từ trái sang phải: `PS`, `CPU` (module rộng, chiếm hai ô), `DI`, `DO`, `AI`, `AO`. Không có module IM riêng.
>   - Từ module CPU có đường nối xuống: nhãn "Cổng DP".
>   - Đường bus phía dưới: "Profibus-DP".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Bus trường Profibus-DP được nối trực tiếp vào cổng DP tích hợp sẵn trên CPU của PLC, không cần module giao diện tách rời.

Đương nhiên, ta có thể kết hợp với giải pháp sử dụng một module giao diện riêng biệt để xây dựng một hệ thống mạng phân cấp, như ví dụ trên *Hình 3.15* minh họa với các sản phẩm của Allen-Bradley.

> **[HÌNH VẼ - Hình 3.15: Ví dụ cấu hình mạng PLC hỗn hợp]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (cấu hình mạng PLC hỗn hợp, sản phẩm Allen-Bradley)
> - **Các thành phần & nhãn chữ trong hình:**
>   - "PLC-5 processor với Ethernet module" (trên cùng bên trái).
>   - "ControlLogix 1": slot 0: CPU Logix5550; slot 1: Ethernet module 1756-ENET; slot 2: ControlNet module 1756-CNB; slot 3: DH+ module 1756-DHRIO.
>   - "ControlLogix 2": slot 0: CPU Logix5550; slot 1: DH+ module 1756-DHRIO; slot 2: ControlNet module 1756-CNB; slot 3: ControlNet module 1756-CNB.
>   - "PLC-5 processor tích hợp giao diện ControlNet" (bên phải).
>   - "PLC-5 processor tích hợp giao diện DH+" (dưới cùng).
>   - Nhãn các đường mạng: "Ethernet", "DH+", "ControlNet", "ControlNet", "DH+".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:**
>   - Ethernet: nối PLC-5 (có Ethernet module) với ControlLogix 1 (module 1756-ENET).
>   - DH+: nối ControlLogix 1 (1756-DHRIO) với ControlLogix 2 (1756-DHRIO).
>   - ControlNet: nối ControlLogix 1 (1756-CNB) với ControlLogix 2 (1756-CNB).
>   - ControlNet: nối ControlLogix 2 (1756-CNB thứ hai) với PLC-5 processor tích hợp giao diện ControlNet.
>   - DH+: nối từ ControlLogix 2 (1756-DHRIO) xuống PLC-5 processor tích hợp giao diện DH+.
>   - Ý nghĩa: kết hợp CPU tích hợp giao diện mạng (PLC-5 tích hợp ControlNet/DH+) với các module giao diện riêng biệt (ControlLogix) để xây dựng hệ thống mạng phân cấp nhiều loại bus.

Cần nói thêm rằng, các CPU có khả năng xử lý truyền thông thường không cung cấp toàn bộ các dịch vụ của mạng, mà chỉ thực hiện một số chức năng cơ bản như đặt chế độ làm việc, trao đổi dữ liệu thuần túy và chẩn đoán lỗi. Tuy nhiên, các hoạt động giao tiếp trực tiếp giữa CPU và các trạm khác trong mạng đòi hỏi các nhà thiết kế PLC phải tổ chức cách thực hiện vòng quét như thế nào cho thích hợp với phương thức giao tiếp, nếu

<!-- PAGE pdf=133 book=118 -->
không hiệu suất trao đổi dữ liệu sẽ rất thấp. Đây cũng là một khía cạnh đáng chú ý cho các nhà tích hợp hệ thống khi thiết kế và lựa chọn mạng truyền thông (xem chương 5).

### 3.2.3 Ghép nối PC

Các mạch giao diện mạng cho máy tính cá nhân cũng có cấu trúc tương tự như cho PLC. Tuy nhiên, vì tính chất đa năng của bộ xử lý trung tâm cũng như của bảng mạch chính (*main-board*), phương án thứ hai cho PLC (CPU tích hợp khả năng truyền thông) không thể thực hiện được ở đây. Các module giao diện mạng cho PC thường được thực hiện dưới một trong các dạng sau:

- Card giao diện mạng cho các khe cắm ISA, PCI, Compact-PCI, ...
- Bộ thích ứng mạng qua cổng nối tiếp hoặc cổng song song
- Card PCMCIA

Ngoài ra, sử dụng Modem (trong hoặc ngoài) cũng là một phương pháp thông dụng để có thể truy nhập mạng qua PC và một đường điện thoại sẵn có.

#### Card giao diện mạng

Tương tự như các PLC, CPU của một máy tính cá nhân sử dụng hệ thống bus nội bộ (bus song song) để giao tiếp với các module vào/ra cho các thiết bị ngoại vi như máy in, bàn phím, màn hình, v.v... Bên cạnh một số module được tích hợp sẵn trên bảng mạch chính, các máy tính cá nhân còn có một số khe cắm cho các module vào/ra khác và hỗ trợ việc mở rộng hệ thống. Một card giao diện mạng cho PC được lắp vào một khe cắm, thông thường theo chuẩn ISA, PCI hoặc Compact-PCI. Trên *Hình 3.16* là ví dụ một sản phẩm của Siemens cho ghép nối máy tính cá nhân PC với PROIBUS-FMS hoặc PROFIBUS-DP.

Trên một card giao diện mạng cho PC thường có một bộ vi xử lý đảm nhiệm chức năng xử lý giao thức. Tuy nhiên, tùy theo từng trường hợp cụ thể mà toàn bộ hay chỉ một phần chức năng thuộc lớp 7 (lớp ứng dụng) được vi xử lý của card thực hiện, phần còn lại sẽ thuộc trách nhiệm của chương trình ứng dụng, thông qua CPU của máy tính.

<!-- PAGE pdf=134 book=119 -->
> **[HÌNH VẼ - Hình 3.16: Card giao diện PROFIBUS CP5412 (Siemens)]**
> - **Loại hình:** Ảnh chụp sản phẩm (card giao diện mạng cho PC)
> - **Các thành phần & nhãn chữ trong hình:** Nhãn "CP 5412 (A2)". Ảnh một bảng mạch card cắm khe (ISA) có các vi mạch, bộ vi xử lý; trên tấm chắn phía cuối card có một cổng cắm D-sub (cổng nối bus PROFIBUS).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Card được cắm vào khe mở rộng của máy tính cá nhân để ghép nối PC với PROFIBUS-FMS hoặc PROFIBUS-DP; trên card có bộ vi xử lý riêng đảm nhiệm xử lý giao thức.

Sử dụng card giao diện, một máy tính cá nhân (công nghiệp) đặt tại trung tâm có thể đồng thời thực hiện nhiệm vụ điều khiển cơ sở thay cho một PLC và đảm nhiệm chức năng hiển thị quá trình, điều khiển giám sát từ xa qua hệ thống bus trường. Thế mạnh của giải pháp "PC-based control" này chính là giá thành thấp và tính năng mở của hệ thống. Một vấn đề cố hữu của máy tính cá nhân là độ tin cậy thấp trong môi trường công nghiệp một phần được khắc phục bởi vị trí đặt xa quá trình kỹ thuật. Hơn thế nữa, có thể thiết kế một cấu hình dự phòng nóng nâng cao độ tin cậy của giải pháp.

#### Bộ thích ứng mạng qua cổng nối tiếp/song song

Trong các cấu hình ứng dụng đơn giản, có thể dùng các bộ thích ứng mạng (*adapter*) nối qua các cổng của máy tính như:

- Các cổng nối tiếp theo chuẩn RS-232 (COM1, COM2)
- Cổng nối tiếp theo chuẩn USB (*Universal Serial Bus*)
- Các cổng song song (LPT1, LPT2)

Như được minh họa trên *Hình 3.17*, một bộ thích ứng mạng có vai trò như một trạm trong mạng, thực hiện chuyển đổi tín hiệu từ một cổng nối tiếp hoặc song song của máy tính sang tín hiệu theo chuẩn của mạng, đồng thời đảm nhiệm việc xử lý giao thức truyền thông.

<!-- PAGE pdf=135 book=120 -->
> **[HÌNH VẼ - Hình 3.17: Ghép nối PC với bus trường qua cổng RS-232]**
> - **Loại hình:** Sơ đồ cấu trúc mạng
> - **Các thành phần & nhãn chữ trong hình:** "PC" (máy tính cá nhân); đường nối nhãn "RS-232"; hộp "Adapter" (bộ thích ứng mạng); đường "bus trường"; hai thiết bị dạng module (PLC/thiết bị trường) nối vào bus trường.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** PC nối qua cổng nối tiếp RS-232 tới Adapter; Adapter nối vào bus trường như một trạm trong mạng, cùng với hai thiết bị module khác. Adapter chuyển đổi tín hiệu từ cổng RS-232 của PC sang tín hiệu theo chuẩn của bus trường và xử lý giao thức truyền thông.

Giải pháp sử dụng bộ thích ứng mạng có ưu điểm là đơn giản và linh hoạt. Tuy nhiên, tốc độ truyền bị hạn chế bởi khả năng cố hữu của các cổng máy tính.

#### Card PCMCIA

Đối với các loại máy tính xách tay không có khả năng mở rộng qua các khe cắm, bên cạnh phương pháp sử dụng bộ thích ứng mạng, ta có thể ghép nối qua khe PCMCIA với kích cỡ của card bằng một thẻ điện thoại. Phương pháp này đặc biệt tiện lợi cho các máy lập trình, đặt cấu hình, tham số hóa và chẩn đoán hệ thống cho các bộ điều khiển và thiết bị trường.

### 3.2.4 Ghép nối vào/ra phân tán

Được lắp đặt gần kề với quá trình kỹ thuật, các thiết bị vào/ra phân tán cho phép tiết kiệm một cách triệt để cáp truyền tín hiệu từ các cảm biến và cơ cấu chấp hành tới bộ điều khiển. Bên cạnh đó, cấu trúc vào/ra phân tán còn cho phép sử dụng các module vào/ra khác nhau, không nhất thiết phải đồng bộ với máy tính điều khiển (PLC, PC, DCS).

Thực ra, một thiết bị vào/ra phân tán chỉ khác với một PLC ở chỗ nó không có bộ xử lý trung tâm (CPU). Thay vào đó, nó được tích hợp các vi mạch giao diện mạng cũng như phần mềm xử lý giao thức. Tùy theo cấu trúc của thiết bị vào/ra phân tán là dạng module hay dạng gọn mà phần giao diện mạng được thực hiện bằng một module riêng biệt hay không. *Hình 3.18* minh họa cách nối mạng PROFIBUS-DP cho một thiết bị vào/ra phân tán có cấu trúc module. Về nguyên tắc, phương pháp này không khác so với cách ghép nối các bộ PLC như đã trình bày trên đây.

<!-- PAGE pdf=136 book=121 -->
> **[HÌNH VẼ - Hình 3.18: Ghép nối vào/ra phân tán qua module giao diện DP]**
> - **Loại hình:** Sơ đồ cấu trúc ghép nối (thiết bị vào/ra phân tán với bus trường)
> - **Các thành phần & nhãn chữ trong hình:**
>   - Nhãn bên trái: "Distributed I/O".
>   - Các module từ trái sang phải: `PS`, `Interface Module` (module rộng), `DI`, `DO`, `AI`, `AO`.
>   - Đường nối từ Interface Module xuống: nhãn "Cổng DP".
>   - Đường bus phía dưới: "Profibus-DP".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Thiết bị vào/ra phân tán cấu trúc module không có CPU; thay vào vị trí CPU là module giao diện (Interface Module) có cổng DP nối vào bus Profibus-DP. Cách ghép nối này về nguyên tắc tương tự cách ghép nối PLC.

### 3.2.5 Ghép nối các thiết bị trường

Các thiết bị đo thông minh, các van điều khiển, các thiết bị quan sát, các bộ khởi động động cơ, các bộ điều khiển số và các biến tần là những thiết bị trường tiêu biểu có thực hiện chức năng xử lý thông tin và thậm chí chức năng điều khiển tại chỗ. Ghép nối các thiết bị trường trực tiếp với nhau và với cấp điều khiển chính là cấu trúc vào/ra tiên tiến nhất, cho phép thực hiện kiến trúc điều khiển phân tán thực sự.

Tương tự như đối với PLC hoặc vào/ra phân tán, việc nối mạng các thiết bị trường với nhau và với cấp điều khiển có thể thực hiện theo hai cách tương ứng là sử dụng một module truyền thông riêng biệt và sử dụng các thiết bị được tích hợp giao diện mạng. Trên *Hình 3.19* và *Hình 3.20* là các cấu hình minh họa cho các phương pháp ghép nối trên với ví dụ mạng DeviceNet.

> **[HÌNH VẼ - Hình 3.19: Ghép nối thiết bị trường sử dụng DeviceNet module]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (minh họa thiết bị)
> - **Các thành phần & nhãn chữ trong hình:**
>   - Đường cáp trục phía trên: "DeviceNet", có hai đầu nối chữ T (T-tap) rẽ nhánh xuống.
>   - Bên trái: "Bộ điều khiển số" nối bằng cáp tới một "DeviceNet module".
>   - Bên phải: "Bộ khởi động động cơ" nối bằng cáp tới một "DeviceNet module".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Mỗi thiết bị trường (bộ điều khiển số, bộ khởi động động cơ) không có giao diện mạng tích hợp, được nối với một DeviceNet module riêng biệt; mỗi DeviceNet module nối lên cáp trục DeviceNet qua một đầu nối T và đường nhánh. Đây là phương pháp ghép nối thiết bị trường sử dụng module truyền thông riêng biệt.

<!-- PAGE pdf=137 book=122 -->
> **[HÌNH VẼ - Hình 3.20: Ghép nối thiết bị trường tích hợp giao diện DeviceNet]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (minh họa thiết bị)
> - **Các thành phần & nhãn chữ trong hình:**
>   - Đường cáp trục phía trên: "DeviceNet", có ba đầu nối chữ T rẽ nhánh xuống.
>   - Ba thiết bị trường: "Truyền động" (bên trái), "Cảm biến điện-quang" (giữa), "Thiết bị quan sát" (bên phải, dạng cột đèn/hộp có ba đèn báo).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Mỗi thiết bị trường có giao diện DeviceNet tích hợp sẵn, được nối trực tiếp qua đường nhánh và đầu nối T vào cáp trục DeviceNet, không cần module truyền thông riêng biệt (so sánh với Hình 3.19).

Đối với các hệ bus được sử dụng rộng rãi trong các ngành công nghiệp chế biến, xu hướng hiện nay một mặt là tích hợp sẵn giao diện mạng, mặt khác bổ sung các chức năng xử lý thông tin và điều khiển trên các thiết bị trường. Công nghệ vi xử lý tiên tiến ngày nay cho phép thực hiện toàn bộ các chức năng đó trên một bản vi mạch nhỏ gọn như minh họa trên *Hình 3.21*. Giải pháp này mang lại hàng loạt các ưu điểm như tiết kiệm dây dẫn, đầu tư ít hơn cho bộ điều khiển, tăng độ tin cậy của toàn hệ thống, tăng khả năng trao đổi thông tin. Hiện nay, Foundation Fieldbus là công nghệ đi đầu xu hướng này.

> **[HÌNH VẼ - Hình 3.21: Kích cỡ bản vi mạch giao diện nối bus trường so với đồng 1 Euro (hình ảnh chụp sản phẩm của hãng Bürkert)]**
> - **Loại hình:** Ảnh chụp sản phẩm
> - **Các thành phần & nhãn chữ trong hình:** Hai bản vi mạch (bo mạch) giao diện nối bus trường nhỏ gọn, có các vi mạch tích hợp, thạch anh, cuộn cảm; bên cạnh là một đồng xu 1 Euro để so sánh kích thước.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Minh họa toàn bộ chức năng giao diện mạng, xử lý thông tin và điều khiển có thể thực hiện trên một bản vi mạch có kích cỡ chỉ cỡ một đồng xu 1 Euro, cho phép tích hợp sẵn vào thiết bị trường.

<!-- PAGE pdf=138 book=NA -->
## 3.3 Phần mềm trong hệ thống mạng

Phần mềm của hệ thống mạng có thể được chia thành các lớp là phần mềm giao thức, phần mềm hệ thống bao gồm trình điều khiển (*driver*) và các trình tích hợp trong hệ điều hành, và phần mềm giao diện ứng dụng. Phần mềm giao thức thực hiện các chức năng thuộc các lớp phía trên trong mô hình OSI (có thể từ lớp 2 trở lên), ví dụ như xây dựng bức điện, bảo toàn dữ liệu, v.v... Trình điều khiển có vai trò liên kết phần cứng giao diện mạng (ví dụ một card PCI) với hệ điều hành. Các trình tích hợp trong hệ điều hành có chức năng quản lý phần cứng, sắp đặt các vùng nhớ và ngắt cho trình điều khiển, kiểm soát giao tiếp giữa các chương trình ứng dụng và phần cứng giao diện mạng. Phần mềm giao diện ứng dụng, còn được gọi là giao diện lập trình, nằm ở lớp trên cùng trước khi tới chương trình ứng dụng. Quan hệ giữa các thành phần phần mềm của một hệ thống mạng được minh họa trên *Hình 3.22*.

> **[HÌNH VẼ - Hình 3.22: Quan hệ giữa các phần mềm trong hệ thống mạng]**
> - **Loại hình:** Sơ đồ khối phân lớp phần mềm
> - **Các thành phần & nhãn chữ trong hình:**
>   - Trên cùng: ba hình elip "Chương trình ứng dụng".
>   - Khối chính (từ trên xuống, chia làm hai nửa trái/phải): "Phần mềm giao diện ứng dụng" (hai ô, trái và phải); "Hệ điều hành" (dải ngang ở giữa, chung cho cả hai bên); "Trình điều khiển" (hai ô, trái và phải); "Phần cứng GD mạng" (hai ô dưới cùng, trái và phải).
>   - Hai cột dọc ở mép trái và mép phải: "PM giao thức" (phần mềm giao thức), kéo dài từ lớp phần mềm giao diện ứng dụng xuống tới lớp trình điều khiển, nằm bên trên phần cứng GD mạng.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:**
>   - Chương trình ứng dụng bên trái có mũi tên hai chiều trực tiếp xuống cột "PM giao thức" bên trái; chương trình ứng dụng bên phải có mũi tên hai chiều trực tiếp xuống cột "PM giao thức" bên phải (trường hợp phần mềm giao thức nằm trên phần cứng giao diện mạng/giao tiếp trực tiếp).
>   - Chương trình ứng dụng ở giữa có hai mũi tên hai chiều xuống hai ô "Phần mềm giao diện ứng dụng" (trái và phải).
>   - Mũi tên rỗng hai chiều nối "Phần mềm giao diện ứng dụng" xuyên qua "Hệ điều hành" xuống "Trình điều khiển" ở mỗi bên.
>   - Thứ tự phân lớp từ trên xuống: Chương trình ứng dụng → Phần mềm giao diện ứng dụng → Hệ điều hành → Trình điều khiển → Phần cứng giao diện mạng.

### 3.3.1 Phần mềm giao thức

*Phần mềm xử lý giao thức* hay nói gọn là *phần mềm giao thức* là một thành phần giao diện mạng, có nhiệm vụ thực hiện các chức năng xử lý giao thức còn lại trong mô hình OSI. Phần mềm giao thức tồn tại dưới ba

<!-- PAGE pdf=139 book=124 -->
hình thức là phần dẻo (*firmware*), thành phần của hệ điều hành hoặc phần mềm thư viện.

#### Firmware

Phần mềm dưới dạng firmware được đổ cứng trong các vi mạch ghép nối ASIC, được chứa trong các bộ nhớ lâu dài (EPROM, Flash-ROM), hoặc được nạp lên một bộ nhớ RAM trước khi đi vào hoạt động. Hình thức sau cùng còn được gọi là *bootloading* hay *downloading*, phổ biến trong các card giao diện cho PC. Hầu hết các ASIC cho bus trường đều chứa toàn bộ phần mềm xử lý giao thức cho tất cả các lớp chức năng, hoặc chỉ một phần trong đó. Trong trường hợp sau, các chức năng còn lại sẽ được thực hiện bổ sung trên ASIC hoặc qua CPU chủ thông qua sử dụng các phần mềm thư viện.

Trong một số trường hợp, CPU chủ chỉ cần truy nhập trực tiếp vào một số vùng trong bộ nhớ của ASIC (ví dụ vùng nhớ DPM), phần tổ chức giao tiếp còn lại do ASIC đảm nhiệm hoàn toàn. Một số vùng nhớ như thanh ghi có thể chứa dữ liệu cấu hình, một số vùng nhớ khác như hộp thư (*mailbox*) có thể chứa các dữ liệu sử dụng cần trao đổi trong mạng.

#### Thành phần của hệ điều hành

Phần mềm giao thức có thể thực hiện dưới hình thức là một thành phần tùy chọn trong hệ điều hành. Thông thường, phần mềm này không thực hiện toàn bộ các lớp giao thức của một hệ thống mạng, mà chỉ thực hiện một số lớp phía trên. Ví dụ, một card giao diện Ethernet đã chứa sẵn firmware cho xử lý giao thức cấp thấp, trong khi hệ điều hành (Windows, UNIX) có thể bổ sung các phần mềm giao thức cấp trên như TCP/IP, IPX/SPX,... Sự khác biệt cơ bản so với dạng firmware là phần mềm xử lý giao thức ở đây do CPU của máy chủ thực hiện, trong khi firmware do vi xử lý của phần cứng giao diện mạng thực hiện. Ưu điểm của cách thực hiện này là sự linh hoạt tối đa cho nền ứng dụng.

#### Phần mềm thư viện

Phần mềm xử lý giao thức thực hiện dưới dạng một thư viện lập trình là hình thức linh hoạt nhất, cho phép nhúng trực tiếp mã xử lý giao thức vào chương trình ứng dụng một cách có lựa chọn. Thông thường, nhà sản xuất phần cứng giao diện mạng có thể cung cấp kèm một thư viện hàm (C/C++). Cũng giống như dạng cài đặt trong hệ điều hành, mã phần mềm

<!-- PAGE pdf=140 book=125 -->
thư viện do CPU của máy chủ thực hiện và thông thường chỉ đảm nhiệm chức năng xử lý giao thức của các lớp trên.

### 3.3.2 Phần mềm giao diện lập trình ứng dụng

Để các chương trình ứng dụng có thể sử dụng các dịch vụ mạng, lớp phần mềm giao diện ứng dụng có thể được thực hiện thông qua các hình thức phần mềm thư viện hoặc server.

#### Thư viện lập trình phổ thông

Các ngôn ngữ lập trình bậc cao thường được sử dụng trên nền máy tính cá nhân hoặc điều khiển nhúng, vì thế rất nhiều phần mềm giao diện ứng dụng được cung cấp dưới dạng thư viện lập trình phổ thông, đặc biệt là cho ngôn ngữ C/C++. Bên cạnh việc định nghĩa một số cấu trúc dữ liệu, các thư viện dưới dạng này cung cấp một tập hợp các hàm hoặc lớp để khai thác các dịch vụ mạng như trao đổi dữ liệu, xác định và thiết lập cấu hình. Một số nhà sản xuất còn cung cấp cả mã nguồn ANSI-C để có thể dịch trên nhiều vi xử lý khác nhau.

Việc sử dụng các thư viện lập trình phổ thông thường gặp một khó khăn lớn. Đó là sự phụ thuộc không những vào các dịch vụ của một mạng cụ thể, mà còn vào cách xây dựng thư viện của nhà cung cấp sản phẩm. Điều đó có nghĩa là, đối với các mạng khác nhau hay thậm chí với cùng một loại mạng, người sử dụng cũng sẽ không có một thư viện lập trình thống nhất. Vì thế, việc tuân theo một chuẩn giao tiếp như MMS (*Manufacturing Message Specification*) sẽ góp phần giảm bớt sự không thống nhất này.

#### Thư viện hàm hoặc khối chức năng chuyên dụng

Lập trình sử dụng hàm và khối chức năng là phương pháp phổ biến trong phát triển các phần mềm điều khiển. Vì thế, các nhà sản xuất PLC hoặc các bộ điều khiển khác (ví dụ trong một hệ DCS) thường cung cấp một số hàm và khối chức năng giao tiếp để có thể sử dụng tích hợp trong môi trường lập trình. Các hàm/khối chức năng này có thể có giao diện theo một chuẩn quốc tế, hoặc do riêng hãng tự đặt. Ví dụ, mô hình giao tiếp và một tập hợp các khối chức năng giao tiếp theo chuẩn IEC 61131-5 có thể tìm thấy nguyên bản hoặc biến thể trong hầu hết các công cụ lập trình cho PLC. Chuẩn 61131-5 sẽ được giới thiệu khái quát trong chương 5 của cuốn sách này.

<!-- PAGE pdf=141 book=126 -->
#### Công nghệ đối tượng thành phần

Một đối tượng thành phần được có thể thực hiện thông qua một thư viện liên kết động, ví dụ DLL (*Dynamic Link Library*) hoặc một chương trình server, cho phép sử dụng bằng nhiều ngôn ngữ lập trình khác nhau. Tốt hơn nữa là nếu các đối tượng thành phần này được thực hiện theo một mô hình chuẩn quốc tế hay chuẩn công nghiệp. Hai mô hình đối tượng thành phần cho các ứng dụng phân tán được sử dụng rộng rãi nhất hiện nay là CORBA (*Common Object Request Broker Architecture*) chuẩn hóa quốc tế bởi tổ chức OMG (*Object Management Group*) và chuẩn Microsoft DCOM (*Distributed Component Object Model*). OPC chính là một chuẩn công nghiệp dựa trên mô hình DCOM và có ý nghĩa quan trọng hơn cả trong lĩnh vực tự động hóa công nghiệp, sẽ được đề cập chi tiết hơn ở chương 5.

## 3.4 Thiết bị liên kết mạng

Để cho dòng dữ liệu giữa hai phần mạng có thể truyền qua lại cho nhau được người ta sử dụng các thiết bị liên kết đặc biệt. Thông thường thì mỗi phần mạng được thiết lập các giao thức truyền thông riêng, các giao thức này có thể giống nhau hoặc khác so với các phần mạng còn lại. Vấn đề là làm thế nào có thể liên kết hai mạng lại, mà người sử dụng hoàn toàn không phải thiết lập lại giao thức truyền thông. Tùy theo những đặc điểm giống và khác nhau giữa hai phần mạng cần liên kết, có thể thực hiện được bằng cách chọn các loại thiết bị liên kết cho phù hợp trong số các loại kết nối như bộ lặp (*repeater*), cầu nối (*bridge*), *router* và *gateway*. Những thiết bị liên kết này được chọn theo nhiệm vụ của chúng theo mô hình ISO/OSI.

### 3.4.1 Bộ lặp

Tín hiệu từ một trạm phát ra trên đường truyền khi tới các trạm khác bao giờ cũng bị suy giảm và biến dạng, ít hay nhiều tùy theo đặc tính của cáp truyền và đặc tính tần số của tín hiệu. Chính vì vậy mà có sự liên quan ràng buộc giữa tốc độ truyền (quyết định tần số tín hiệu) với chiều dài tối đa của dây dẫn. Mặt khác, các chuẩn truyền dẫn như RS-485 cũng qui định chặt chẽ đặc tính điện học của các thiết bị ghép nối (được coi như tải), dẫn đến sự hạn chế về số trạm tham gia. Để mở rộng khoảng cách

<!-- PAGE pdf=142 book=127 -->
truyền cũng như nâng cao số trạm tham gia thì cách thông thường là sử dụng các bộ lặp (*repeater*).

Vai trò của bộ lặp là sao chép, khuếch đại và hồi phục tín hiệu mang thông tin trên đường truyền. Hai phần mạng có thể liên kết với nhau qua một bộ lặp được gọi là các đoạn mạng (*segment*), chúng phải giống nhau hoàn toàn cả về tất cả các lớp giao thức và kể cả đường truyền vật lý. Mặc dù các đoạn mạng về mặt logic vẫn thuộc một mạng duy nhất, tức các trạm của chúng phải có địa chỉ riêng biệt, mỗi đoạn mạng được coi như cách ly về mặt điện học. Vì vậy, số lượng các trạm trong toàn mạng có thể lớn hơn chuẩn truyền dẫn qui định.

Như *Hình 3.23* minh họa, chức năng của một bộ lặp có thể coi như thuộc phần dưới của lớp vật lý nếu đối chiếu với mô hình OSI. Chú ý rằng, bộ lặp chỉ nối được hai đoạn đường dẫn của cùng một hệ thống truyền thông, thực hiện cùng một giao thức và môi trường truyền dẫn cũng hoàn toàn giống nhau. Trường hợp một thiết bị có chức năng kết nối hai đoạn mạng có môi trường truyền dẫn khác nhau (ví dụ một bên dùng cáp quang, một bên dùng cáp đồng trục), ta dùng khái niệm *bộ chuyển đổi* hoặc *bộ thích ứng*.

> **[HÌNH VẼ - Hình 3.23: Repeater trong mô hình OSI]**
> - **Loại hình:** Mô hình lớp OSI
> - **Các thành phần & nhãn chữ trong hình:**
>   - Bên trái: "CT ứng dụng" (chương trình ứng dụng) trên chồng 7 lớp đánh số từ trên xuống `7`, `6`, `5`, `4`, `3`, `2`, `1`.
>   - Bên phải: "CT ứng dụng" trên chồng 7 lớp `7` … `1` tương tự.
>   - Ở giữa: khối "Repeater" chỉ có một lớp `1`.
>   - Nhãn đường truyền: "VD: Profibus segment 1" (giữa trạm trái và Repeater), "VD: Profibus segment 2" (giữa Repeater và trạm phải).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Lớp 1 của trạm bên trái nối qua Profibus segment 1 tới lớp 1 của Repeater; lớp 1 của Repeater nối qua Profibus segment 2 tới lớp 1 của trạm bên phải. Repeater chỉ hoạt động ở lớp 1 (lớp vật lý, phần dưới), nối hai đoạn mạng có cùng giao thức và cùng môi trường truyền dẫn.

Khác với một bộ khuếch đại tín hiệu, một bộ lặp không chỉ làm nhiệm vụ khuếch đại các tín hiệu bị suy giảm, mà còn chỉnh dạng và tái tạo tín hiệu trong trường hợp tín hiệu bị nhiễu. Một bộ lặp tuy không có một địa

<!-- PAGE pdf=143 book=128 -->
chỉ riêng, không tham gia trực tiếp vào các hoạt động giao tiếp nhưng vẫn được coi là một trạm, hay một thành viên trong mạng.

### 3.4.2 Cầu nối

Cầu nối (*bridge*) phục vụ cho việc liên kết các mạng con với nhau, chỉ khi phần phía trên của lớp 2 của chúng (được gọi là lớp điều khiển kết nối logic, *Logical Link Control-LLC*) làm việc với cùng một giao thức. Môi trường truyền dẫn và phương pháp điều khiển truy nhập đường dẫn cho mỗi một mạng con có thể khác nhau. Cầu nối được sử dụng khi liên kết các mạng con có cấu trúc khác nhau hoặc do một yêu cầu thiết kế đặc biệt nào đó. Nhiệm vụ của cầu nối nhiều khi chỉ để giải quyết vấn đề điều khiển truy nhập môi trường (MAC), còn chức năng của lớp LLC không bị thay đổi gì. Trong trường hợp này, cầu nối có thể được sử dụng cho ghép nối các mạng con mà môi trường truyền dẫn có thể khác nhau, ví dụ giữa cáp đồng trục với cáp quang, hoặc ghép nối các mạng con có phương pháp truy nhập bus khác nhau, ví dụ giữa Token Ring và Ethernet.

*Hình 3.24* minh họa nguyên tắc làm việc của một cầu nối. Đối chiếu với mô hình OSI thì một cầu nối làm việc trên cơ sở lớp LLC, tức phần trên của lớp 2. Như vậy, nó sẽ phải thực hiện các giao thức phía dưới lớp này cho cả hai phần mạng để có thể chuyển đổi các bức điện qua lại. Bản thân một cầu nối không có địa chỉ mạng riêng.

> **[HÌNH VẼ - Hình 3.24: Bridge trong mô hình OSI]**
> - **Loại hình:** Mô hình lớp OSI
> - **Các thành phần & nhãn chữ trong hình:**
>   - Bên trái: "CT ứng dụng" trên chồng 7 lớp `7`, `6`, `5`, `4`, `3`, `2`, `1`.
>   - Bên phải: "CT ứng dụng" trên chồng 7 lớp `7` … `1` tương tự.
>   - Ở giữa: khối "Bridge" gồm một lớp `LLC` chung ở trên cùng; bên dưới chia hai nhánh, mỗi nhánh gồm `MAC` và lớp `1`.
>   - Nhãn đường truyền: "VD: Token Bus" (giữa trạm trái và Bridge), "VD: Ethernet" (giữa Bridge và trạm phải).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Lớp 1 của trạm trái nối qua mạng Token Bus tới nhánh (MAC + lớp 1) bên trái của Bridge; nhánh (MAC + lớp 1) bên phải của Bridge nối qua mạng Ethernet tới lớp 1 của trạm phải. Hai nhánh MAC/lớp 1 khác nhau được liên kết bởi lớp LLC chung: Bridge làm việc trên cơ sở lớp LLC (phần trên của lớp 2), thực hiện các giao thức phía dưới (MAC, lớp vật lý) cho cả hai phần mạng để chuyển đổi bức điện qua lại.

<!-- PAGE pdf=144 book=129 -->
### 3.4.3 Router

Router có nhiệm vụ liên kết hai mạng với nhau trên cơ sở lớp 3 theo mô hình OSI. Router cũng có chức năng xác định đường đi tối ưu cho một gói dữ liệu cho hai đối tác thuộc các mạng khác nhau (*routing*). Các mạng được liên kết có thể khác nhau ở hai lớp 1 và 2, nhưng bắt buộc phải giống nhau ở lớp 3. Mỗi mạng đều có một địa chỉ riêng biệt và một không gian địa chỉ riêng. Điều đó có nghĩa là, hai trạm thuộc hai mạng khác nhau có thể có cùng một địa chỉ, tuy nhiên chúng được phân biệt bởi địa chỉ của mạng. Cũng như các nút mạng khác, tương ứng với mỗi mạng router có một địa chỉ riêng. Như vậy, nếu một router ghép nối n mạng thì bản thân nó có n địa chỉ - các trạm trong một mạng chỉ nhìn thấy một địa chỉ của router.

*Hình 3.25* mô tả nguyên tắc làm việc của router trong mô hình OSI. Đối với bus trường, lớp 3 hầu như không có ý nghĩa, vì vậy router chỉ có vai trò quan trọng trong các hệ thống mạng cao cấp hơn như mạng cục bộ (LAN) hoặc mạng diện rộng (WAN).

> **[HÌNH VẼ - Hình 3.25: Router trong mô hình OSI]**
> - **Loại hình:** Mô hình lớp OSI (sơ đồ ghép nối liên mạng qua router).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Bên trái: chồng giao thức 7 lớp (từ trên xuống: 7, 6, 5, 4, 3, 2, 1), phía trên ghi "CT ứng dụng".
>   - Bên phải: chồng giao thức 7 lớp (7, 6, 5, 4, 3, 2, 1), phía trên ghi "CT ứng dụng".
>   - Ở giữa: khối "Router" gồm một lớp 3 chung ở trên, bên dưới tách thành hai nhánh, mỗi nhánh có lớp 2 và lớp 1 riêng.
>   - Đường nối giữa lớp 1 trạm trái và lớp 1 nhánh trái của router ghi "VD: Token Ring".
>   - Đường nối giữa lớp 1 nhánh phải của router và lớp 1 trạm phải ghi "VD: X.25".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Router thực hiện đủ 3 lớp dưới (1, 2, 3); lớp 3 dùng chung cho cả hai mạng, còn lớp 1 và lớp 2 riêng cho từng mạng. Do đó hai mạng được liên kết có thể khác nhau ở lớp 1 và 2 (ví dụ một bên là Token Ring, một bên là X.25) nhưng phải giống nhau ở lớp 3. Các lớp 4–7 chỉ có ở hai trạm đầu cuối (chương trình ứng dụng).

Trong việc giao tiếp liên mạng thì mã địa chỉ trong một bức điện bao gồm nhiều thành phần, trong đó có địa chỉ của nơi gửi, nơi nhận cũng như các thành phần mô tả địa chỉ mạng mà bức điện cần đi qua. Để thực hiện được việc tìm đường đi tối ưu, router phải thay đổi các thành phần liên quan trong mã địa chỉ này trước khi truyền tiếp dữ liệu đi, nhờ một thuật

<!-- PAGE pdf=145 book=130 -->
toán cho trước và một bảng chứa những thông tin cần thiết của các mạng tham gia.

Tiêu chuẩn cho đường đi tối ưu phụ thuộc vào qui định cụ thể, ví dụ đường truyền đến địa chỉ cần gửi là ngắn nhất, thời gian truyền thông tin ngắn nhất, qua ít thiết bị truyền tin trung gian nhất hay giá thành hợp lý nhất, hoặc cũng có thể kết hợp nhiều yếu tố khác nhau.

### 3.4.4 Gateway

Gateway được sử dụng để liên kết các hệ thống mạng khác nhau (các hệ thống bus khác nhau). Nhiệm vụ chính của gateway là chuyển đổi giao thức ở cấp cao, thường được thực hiện bằng các thành phần phần mềm. Như vậy, gateway không nhất thiết phải là một thiết bị đặc biệt, mà có thể là một máy tính PC với các phần mềm cần thiết. Tuy nhiên, cũng có các sản phẩm phần cứng chuyên dụng thực hiện chức năng gateway.

*Hình 3.26* minh họa nguyên tắc làm việc của một gateway. Chính vì nguyên tắc hoạt động trên lớp ứng dụng, nên gateway cho phép liên kết các hệ thống theo mô hình kiến trúc bảy lớp OSI và cả các hệ thống không theo mô hình này.

> **[HÌNH VẼ - Hình 3.26: Gateway trong mô hình OSI]**
> - **Loại hình:** Mô hình lớp OSI (sơ đồ ghép nối liên mạng qua gateway).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Bên trái: chồng giao thức 7 lớp (7, 6, 5, 4, 3, 2, 1), phía trên ghi "CT ứng dụng".
>   - Ở giữa: khối "Gateway" gồm một lớp 7 chung ở trên cùng, bên dưới tách thành hai chồng riêng, mỗi chồng có đủ các lớp 6, 5, 4, 3, 2, 1.
>   - Bên phải: chồng giao thức 7 lớp (7, 6, 5, 4, 3, 2, 1), phía trên ghi "CT ứng dụng".
>   - Đường nối giữa lớp 1 trạm trái và lớp 1 chồng trái của gateway ghi "VD: Profibus".
>   - Đường nối giữa lớp 1 chồng phải của gateway và lớp 1 trạm phải ghi "VD: Interbus-S".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Gateway thực hiện đủ cả 7 lớp; chỉ lớp 7 (lớp ứng dụng) dùng chung, các lớp 1–6 riêng cho từng mạng. Nhờ vậy gateway chuyển đổi giao thức ở cấp cao và cho phép liên kết hai hệ thống bus hoàn toàn khác nhau (ví dụ Profibus với Interbus-S).

Một câu hỏi mang tính chất lý thuyết nhiều hơn là ý nghĩa thực tế là khả năng liên kết hay khả năng chuyển đổi giữa các hệ thống mạng khác

<!-- PAGE pdf=146 book=131 -->
nhau, đặc biệt là giữa các hệ thống bus trường⁶. Trong khi việc chuẩn hóa các hệ thống bus còn mang nhiều vấn đề thì người sử dụng thường mong đợi sự tương thích giữa chúng ở một mức độ nào đó. Tuy nhiên, trước khi trả lời câu hỏi này ta cần phải làm rõ hai vấn đề sau:

- Sự liên kết hay chuyển đổi giữa hai hệ thống mạng nói chung và ở cấp trường nói riêng nhằm mục đích cụ thể gì?
- Hai hệ thống mạng có cùng thực hiện một số dịch vụ tương đương hay không?

Nếu như mục đích của việc liên kết chỉ là khả năng truy nhập dữ liệu xuyên suốt mạng, thì không nhất thiết phải dùng những bộ chuyển đổi "trực tuyến" (*on-wire*). Một giải pháp đơn giản, thông dụng hơn nhiều là sử dụng một thiết bị trung gian có vai trò tương tự như một gateway, ví dụ một PLC hay một PC, như trong các cấu hình hệ thống phân cấp thường gặp trong thực tế.

## 3.5 Các linh kiện mạng khác

#### Bộ nối (connector)

Bộ nối là linh kiện liên kết giữa cáp truyền với phần cứng giao diện mạng của một thiết bị tham gia. Các phích cắm Sub-D (RS-485, RS-232), các bộ nối chữ T (Ethernet), các bộ nối cáp quang (*optical link module*, OLM) là một vài ví dụ tiêu biểu. Đối với cấu trúc mạng đường thẳng kiểu *daisy-chain*, người ta có thể kết hợp chức năng trở đầu cuối trên bộ nối. Trên *Hình 3.27* là hình ảnh một phích cắm PROFIBUS, trên đó có công tắc chuyển chế độ trở đầu cuối (ON = chặn, OFF = không chặn).

> **[HÌNH VẼ - Hình 3.27: Một bộ nối PROFIBUS (Sub-D)]**
> - **Loại hình:** Ảnh chụp thiết bị (phích cắm/bộ nối bus).
> - **Các thành phần & nhãn chữ trong hình:** Vỏ bộ nối PROFIBUS dạng hộp chữ nhật, mặt trước có đầu cắm Sub-D 9 chân; bên hông có công tắc gạt chuyển chế độ trở đầu cuối (ON/OFF); phía trên có vít/khớp bắt cáp. Các chữ in nhỏ trên vỏ không đọc rõ.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Bộ nối liên kết cáp truyền PROFIBUS với giao diện mạng (Sub-D) của thiết bị tham gia; tích hợp trở đầu cuối có thể bật/tắt bằng công tắc (ON = chặn, OFF = không chặn), phù hợp cho cấu trúc đường thẳng kiểu daisy-chain.

---

⁶ Phải nói một cách chính xác hơn là khả năng liên kết giữa các thiết bị hỗ trợ hai hệ thống mạng khác nhau.

<!-- PAGE pdf=147 book=132 -->
Thông thường, các bộ nối chỉ có chức năng thích ứng giao diện cơ học. Đối với một mạng cáp quang, các bộ nối thường phức tạp hơn rất nhiều. Bên cạnh việc thực hiện việc chuyển đổi qua lại giữa các tín hiệu điện và quang, một số bộ nối quang còn có chức năng cách ly và by-pass để có thể tách một trạm ra khỏi mạng trong trường hợp có sự cố trên trạm.

#### Bộ chia (hub)

Trong một mạng hoặc một phần mạng có cấu trúc hình sao, một trạm trung tâm đóng vai trò trung chuyển thông tin một cách thụ động được gọi là bộ chia (*hub, tap, ports,...*). Giống như một ổ chia điện, bộ chia chỉ có chức năng đơn thuần là phân chia và chuyển tiếp thông tin từ một cổng sang tất cả các cổng còn lại. Nguyên tắc làm việc của bộ chia được minh họa trên *Hình 3.28*. Ví dụ, thông tin từ trạm 2 gửi cho một trạm bất kỳ cũng sẽ được chuyển tới tất cả các trạm khác. Vì vậy, tuy cấu trúc về mặt vật lý ở đây là hình sao, nhưng cấu trúc về mặt logic lại là dạng bus.

Lưu ý rằng trong một số mạng đơn giản, ví dụ DeviceNet hoặc AS-Interface, một module vào/ra cũng có thể kết hợp đóng vai trò một bộ chia.

> **[HÌNH VẼ - Hình 3.28: Nguyên tắc làm việc của bộ chia và bộ chuyển mạch]**
> - **Loại hình:** Sơ đồ cấu trúc mạng hình sao (hai sơ đồ đặt cạnh nhau).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Sơ đồ trái: khối trung tâm "HUB" nối hình sao tới 6 trạm đánh số 1, 2, 3 (hàng trên) và 4, 5, 6 (hàng dưới).
>   - Sơ đồ phải: khối trung tâm "SWITCH" nối hình sao tới 6 trạm đánh số 1, 2, 3 (hàng trên) và 4, 5, 6 (hàng dưới).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:**
>   - Bên trái (HUB): mũi tên từ trạm 2 đi vào HUB; từ HUB có mũi tên đi ra tới tất cả các trạm còn lại 1, 3, 4, 5, 6 — bộ chia chuyển tiếp thông tin từ một cổng sang tất cả các cổng còn lại (vật lý hình sao, logic dạng bus).
>   - Bên phải (SWITCH): mũi tên từ trạm 2 đi vào SWITCH; từ SWITCH chỉ có một mũi tên đi ra tới trạm 4 (các đường tới 1, 3, 5, 6 không có mũi tên) — bộ chuyển mạch chỉ chuyển bức điện tới cổng tương ứng với trạm đích, giúp hạn chế xung đột.

#### Bộ chuyển mạch (switch)

Một bộ chuyển mạch được sử dụng để ghép nối nhiều thiết bị vào mạng, tương tự như một bộ chia. Khác với một bộ chia, một bộ chuyển mạch đóng vai trò chủ động, kiểm soát toàn bộ các hoạt động giao tiếp trong mạng. Thông tin từ một trạm gửi tới một trạm khác không được chuyển tới các cổng khác ngoài cổng tương ứng với trạm đích. *Hình 3.28* bên phải minh họa nguyên tắc hoạt động của một bộ chuyển mạch. Một bức điện từ trạm 2 gửi cho trạm 4 chỉ được chuyển tới cổng tương ứng với trạm 4. Cơ chế này giúp cho hạn chế xung đột trên đường truyền, đặc biệt với các phương pháp truy nhập bus ngẫu nhiên.

<!-- PAGE pdf=148 book=133 -->
## 3.6 Ghi chú và tài liệu tham khảo

Nguồn tài liệu phong phú nhất, tuy không đi sâu về cơ sở về các thành phần hệ thống mạng có thể tìm thấy trong các tài liệu giới thiệu sản phẩm hoặc các trang Web của các nhà sản xuất.

#### Tài liệu tham khảo

- [1] Siemens: SIMATIC NET - Industrial Communication Networks. Siemens AG 1998.
- [2] Rockwell Automation: *Manuals On-line, DataDisc 1*. Rockwell International Corporation, Inc. 1999.
- [3] SISCO: *Overview and Introduction to the Manufacturing Message Specification (MMS)*. Revision 2, SISCO Inc., 1995.
- [4] IEC 61131-5: *Programmable Controllers – Part 5: Communication*. International Electrotechnical Commission.
- [5] OPC Taskforce: *OLE for Process Control - Data Access Specification*, Version 2.0A, 1998, www.opcfoundation.org.

#### Các trang Web về bus trường

- [6] AS-Interface: http://www.as-interface.com
- [7] Bitbus: http://www.bitbus.org
- [8] CAN: http://www.can-cia.de
- [9] ControlNet: http://www.controlnet.org
- [10] DeviceNet: http://www.odva.org
- [11] EIB: http://www.eiba.org
- [12] Foundation Fieldbus: http://www.fieldbus.org
- [13] INTERBUS: http://www.interbusclub.com
- [14] LON: http://www.echelon.com
- [15] Modbus: http://www.modicon.com
- [16] P-NET: http://www.p-net.dk
- [17] PROFIBUS: http://www.profibus.com
- [18] SwiftNet: http://www.shipstar.com
- [19] WorldFIP: http://www.worldfip.org

<!-- PAGE pdf=149 book=NA -->
# Chương 4: Các hệ thống bus tiêu biểu

## 4.1 PROFIBUS

PROFIBUS (<u>Pro</u>cess <u>Fi</u>eld <u>Bus</u>) là một hệ thống bus trường được phát triển tại Đức từ năm 1987, do 21 công ty và cơ quan nghiên cứu hợp tác. Sau khi được chuẩn hóa quốc gia với DIN 19245, PROFIBUS đã trở thành chuẩn châu Âu EN 50 170 trong năm 1996 và chuẩn quốc tế IEC 61158 vào cuối năm 1999. Bên cạnh đó, PROFIBUS còn được đưa vào trong chuẩn IEC 61784 – một chuẩn mở rộng trên cơ sở IEC 61158 cho các hệ thống sản xuất công nghiệp. Với sự ra đời của các chuẩn mới IEC 61158 và IEC 61784 cũng như với các phát triển mới gần đây, PROFIBUS không chỉ dừng lại là một *hệ thống truyền thông*, mà còn được coi là một *công nghệ tự động hóa*.

Với mục đích quảng bá cũng như hỗ trợ việc phát triển và sử dụng các sản phẩm tương thích PROFIBUS, một tổ chức người sử dụng đã được thành lập, mang tên *PROFIBUS Nutzerorganisation* (PNO). Từ năm 1995, tổ chức này nằm trong một hiệp hội lớn mang tên *PROFIBUS International* (PI) với hơn 1.100 thành viên trên toàn thế giới.

PROFIBUS định nghĩa các đặc tính của một hệ thống bus cho phép kết nối nhiều thiết bị khác nhau, từ các các thiết bị trường cho tới vào/ra phân tán, các thiết bị điều khiển và giám sát. PROFIBUS định nghĩa ba loại giao thức là PROFIBUS-FMS, PROFIBUS-DP và PROFIBUS-PA. FMS là giao thức nguyên bản của PROFIBUS, được dùng chủ yếu cho việc giao tiếp giữa các máy tính điều khiển và điều khiển giám sát. Bước tiếp theo là sự ra đời của DP vào năm 1993 - một giao thức đơn giản và nhanh hơn nhiều so với FMS. PROFIBUS-DP được xây dựng tối ưu cho việc kết nối các thiết bị vào/ra phân tán và các thiết bị trường với các máy tính điều khiển. PROFIBUS-FMS và PROFIBUS-DP lúc đầu được sử dụng phổ biến trong các ngành công nghiệp chế tạo, lắp ráp. Tuy nhiên gần đây, vai trò của PROFIBUS-FMS ngày càng mờ nhạt bởi sự cạnh tranh của các hệ dựa trên nền Ethernet (Ethernet/IP, PROFINet, High-Speed Ethernet,...). Trong khi

<!-- PAGE pdf=150 book=135 -->
đó, phạm vi ứng dụng của PROFIBUS-DP ngày càng lan rộng sang nhiều lĩnh vực khác. PROFIBUS-PA là kiểu đặc biệt được sử dụng ghép nối trực tiếp các thiết bị trường trong các lĩnh vực tự động hóa các quá trình có môi trường dễ cháy nổ, đặc biệt trong công nghiệp chế biến. Thực chất, PROFIBUS-PA chính là sự mở rộng của PROFIBUS-DP xuống cấp trường cho lĩnh vực công nghiệp chế biến. Ngày nay, PROFIBUS là hệ bus trường hàng đầu thế giới với hơn 20% thị phần và với hơn 5 triệu thiết bị lắp đặt trong khoảng 500.000 ứng dụng. Có thể nói, PROFIBUS là giải pháp chuẩn, đáng tin cậy cho nhiều phạm vi ứng dụng khác nhau, đặc biệt là các ứng dụng có yêu cầu cao về tính năng thời gian.

### 4.1.1 Kiến trúc giao thức

PROFIBUS chỉ thực hiện các lớp 1, lớp 2 và lớp 7 theo mô hình qui chiếu OSI, như minh họa trên *Hình 4.1*. Tuy nhiên, PROFIBUS-DP và -PA bỏ qua cả lớp 7 nhằm tối ưu hóa việc trao đổi dữ liệu quá trình giữa cấp điều khiển với cấp chấp hành. Một số chức năng còn thiếu được bổ sung qua lớp giao diện sử dụng nằm trên lớp 7. Bên cạnh các hàm dịch vụ DP cơ sở và mở rộng được qui định tại lớp giao diện sử dụng, hiệp hội PI còn đưa ra một số qui định chuyên biệt (*profiles*) về đặc tính và chức năng đặc thù của thiết bị cho một số lĩnh vực ứng dụng tiêu biểu. Các đặc tả này nhằm mục đích tạo khả năng tương tác và thay thế lẫn nhau của thiết bị từ nhiều nhà sản xuất.

> **[HÌNH VẼ - Hình 4.1: Kiến trúc giao thức của PROFIBUS]**
> - **Loại hình:** Mô hình lớp OSI (sơ đồ kiến trúc giao thức dạng bảng).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Ba cột tiêu đề: **PROFIBUS-FMS**, **PROFIBUS-DP**, **PROFIBUS-PA**.
>   - Các hàng (từ trên xuống), nhãn cột trái:
>     - "Giao diện sử dụng": cột FMS có "FMS-Profiles"; cột DP có "DP-Profiles"; cột PA có "PA-Profiles"; bên dưới DP-Profiles và PA-Profiles là khối "Các chức năng DP mở rộng" (trải sang cả phần DP và PA) và dưới cùng là "Các chức năng DP cơ sở" (chung cho DP và PA).
>     - "Lớp 7": chỉ cột FMS có "Fieldbus Message Specification (FMS)"; DP và PA để trống (không có lớp 7).
>     - "Lớp 3-6": "Không thể hiện" (trải ngang cả ba cột).
>     - "Lớp 2": "Fieldbus Data Link (FDL)" (chung cho cả ba cột).
>     - "Lớp 1": "RS-485/RS-485IS/Cáp quang" (cho FMS và DP); "MBP (IEC 1158-2)" (cho PA).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** PROFIBUS chỉ thực hiện lớp 1, 2 và 7; các lớp 3–6 không thể hiện. FMS có lớp 7 (FMS), còn DP và PA bỏ qua lớp 7, dùng trực tiếp các chức năng DP cơ sở/mở rộng ở lớp giao diện sử dụng. Cả ba giao thức dùng chung lớp liên kết dữ liệu FDL. PA dùng cùng giao diện sử dụng như DP nhưng lớp vật lý khác: MBP (IEC 1158-2) thay vì RS-485/RS-485IS/cáp quang.

Cả ba giao thức FMS, DP và PA đều có chung lớp liên kết dữ liệu (lớp FDL). PROFIBUS-PA có cùng giao diện sử dụng như DP, tuy nhiên tính

<!-- PAGE pdf=151 book=136 -->
năng của các thiết bị được qui định khác nhằm phù hợp với môi trường làm việc dễ cháy nổ. Kỹ thuật truyền dẫn MBP (*<u>M</u>anchester coded, <u>B</u>us <u>P</u>owered*) theo IEC 1158-2 cũ được áp dụng ở đây đảm bảo vấn đề an toàn và cung cấp nguồn cho các thiết bị qua cùng dây dẫn bus. Để tích hợp các đoạn mạng DP và PA có thể dùng các bộ chuyển đổi (*DP/PA-Link, DP/PA-Coupler*) có sẵn trên thị trường.

Lớp ứng dụng của FMS bao gồm hai lớp con là FMS (*Fieldbus Message Specification*) và LLI (*Lower Layer Interface*), trong đó FMS chính là một tập con của chuẩn MMS (xem chi tiết trong chương 5). Lớp FMS đảm nhiệm việc xử lý giao thức sử dụng và cung cấp các dịch vụ truyền thông, trong khi LLI có vai trò trung gian cho FMS kết nối với lớp 2 mà không phụ thuộc vào các thiết bị riêng biệt. Lớp LLI còn có nhiệm vụ thực hiện các chức năng bình thường thuộc các lớp 3-6, ví dụ tạo và ngắt nối, kiểm soát lưu thông. PROFIBUS-FMS và PROFIBUS-DP sử dụng cùng một kỹ thuật truyền dẫn và phương pháp truy nhập bus, vì vậy có thể cùng hoạt động trên một đường truyền vật lý duy nhất.

Lớp vật lý của PROFIBUS qui định về kỹ thuật truyền dẫn tín hiệu, môi trường truyền dẫn, cấu trúc mạng và các giao diện cơ học. Các kỹ thuật truyền dẫn được sử dụng ở đây là RS-485, RS-485-IS và cáp quang (đối với DP và FMS) cũng như MBP (đối với PA). RS-485-IS (*IS: Intrinsically Safe*) được phát triển trên cơ sở RS-485 để có thể sử dụng trong môi trường đòi hỏi an toàn cháy nổ.

Lớp liên kết dữ liệu ở PROFIBUS được gọi là FDL (*Fieldbus Data Link*), có chức năng kiểm soát truy nhập bus, cung cấp các dịch vụ cơ bản (cấp thấp) cho việc trao đổi dữ liệu một cách tin cậy, không phụ thuộc vào phương pháp truyền dẫn ở lớp vật lý.

### 4.1.2 Cấu trúc mạng và kỹ thuật truyền dẫn

#### Truyền dẫn với RS-485

Chuẩn PROFIBUS theo IEC 61158 qui định các đặc tính điện học và cơ học của giao diện RS-485 cũng như môi trường truyền thông, trên cơ sở đó các ứng dụng có thể lựa chọn các thông số thích hợp. Các đặc tính điện học bao gồm:

- Tốc độ truyền thông từ 9,6 kbit/s đến 12 MBit/s

<!-- PAGE pdf=152 book=137 -->
- Cấu trúc đường thẳng kiểu đường trục/đường nhánh (*trunk-line/drop-line*) hoặc *daisy-chain*, trong đó các tốc độ truyền từ 1,5 Mbit/s trở lên yêu cầu cấu trúc *daisy-chain*.
- Cáp truyền được sử dụng là đôi dây xoắn có bảo vệ (STP). Hiệp hội PI khuyến cáo dùng cáp loại A.
- Trở kết thúc có dạng tin cậy (*fail-safe biasing* ) với các điện trở lần lượt là 390Ω-220Ω-390Ω.
- Chiều dài tối đa của một đoạn mạng từ 100 đến 1200m, phụ thuộc vào tốc độ truyền được lựa chọn. Quan hệ giữa tốc độ truyền và chiều dài tối đa của một đoạn mạng được tóm tắt trong bảng 4.1.
- Số lượng tối đa các trạm trong mỗi đoạn mạng là 32. Có thể dùng tối đa 9 bộ lặp tức 10 đoạn mạng. Tổng số trạm tối đa trong một mạng là 126.
- Chế độ truyền tải không đồng bộ và hai chiều không đồng thời.
- Phương pháp mã hóa bit NRZ.

**Bảng 4.1: Chiều dài tối đa của một đoạn mạng PROFIBUS (cáp STP loại A)**

| Tốc độ (kbit/s) | 9,6/19,2/45,45/93,75 | 187.5 | 500 | 1500 | 3000/6000/12000 |
|---|---|---|---|---|---|
| Chiều dài (mét) | 1200 | 1000 | 400 | 200 | 100 |

Về giao diện cơ học cho các bộ nối, loại D-Sub 9 chân được sử dụng phổ biến nhất với cấp bảo vệ IP20. Trong trường hợp yêu cầu cấp bảo vệ IP65/67, có thể sử dụng một trong các loại sau đây:

- Bộ nối tròn M12 theo chuẩn IEC 947-5-2
- Bộ nối Han-Brid theo khuyến cáo của DESINA
- Bộ nối kiểu lai của Siemens.

#### Truyền dẫn với RS-485IS

Một trong những ưu điểm của RS-485 là cho phép truyền tốc độ cao, vì thế nó được phát triển để có thể phù hợp với môi trường đòi hỏi an toàn cháy nổ. Với RS-485IS (*IS : Intrinsically Safe*), tổ chức PNO đã đưa ra các chỉ dẫn và các qui định ngặt nghèo về mức điện áp và mức dòng tiêu thụ của các thiết bị làm cơ sở cho các nhà cung cấp. Khác với mô hình FISCO chỉ cho phép một nguồn tích cực an toàn riêng, ở đây mỗi trạm đều là một nguồn tích cực. Khi ghép nối tất cả các nguồn tích cực, dòng tổng cộng của

<!-- PAGE pdf=153 book=138 -->
tất cả các trạm không được phép vượt quá một giá trị tối đa cho phép. Các thử nghiệm cho thấy cũng có thể ghép nối tối đa 32 trạm trong một đoạn mạng RS-485IS.

#### Truyền dẫn với cáp quang

Cáp quang thích hợp đặc biệt trong các lĩnh vực ứng dụng có môi trường làm việc nhiễu mạnh hoặc đòi hỏi phạm vi phủ mạng lớn. Các loại cáp quang có thể sử dụng ở đây là:

- Sợi thủy tinh đa chế độ với khoảng cách truyền tối đa 2-3km và sợi thủy tinh đơn chế độ với khoảng cách truyền có thể trên 15km.
- Sợi chất dẻo với chiều dài tối đa 80m và sợi HCS với chiều dài tối đa 500m.

Do đặc điểm liên kết điểm-điểm ở cáp quang, cấu trúc mạng chỉ có thể là hình sao hoặc mạch vòng. Trong thực tế, cáp quang thường được sử dụng hỗn hợp với RS-485 nên cấu trúc mạng phức tạp hơn.

#### Truyền dẫn với MBP

Trong một số ngành công nghiệp chế biến, đặc biệt là ngành xăng dầu, hóa chất, môi trường làm việc rất nhạy cảm với xung điện nên mức điện áp cao trong chuẩn truyền dẫn RS-485 không thích hợp. PROFIBUS-PA sử dụng lớp vật lý theo phương pháp MBP (chuẩn IEC 1158-2 cũ). Phương pháp mã hóa bit Manchester rất bền vững với nhiễu nên cho phép sử dụng mức tín hiệu thấp hơn nhiều so với RS-485, đồng thời cho phép các thiết bị tham gia bus được cung cấp nguồn với cùng đường dẫn tín hiệu.

Kỹ thuật truyền dẫn MBP thông thường được sử dụng cho một đoạn mạng an toàn riêng (thiết bị trường trong khu vực dễ cháy nổ), được ghép nối với đoạn RS-485 qua các bộ nối đoạn (*segment coupler*) hoặc các liên kết (*link*). Một *segment coupler* hoạt động theo nguyên tắc chuyển đổi tín hiệu ở lớp vật lý, vì vậy có sự hạn chế về tốc độ truyền bên đoạn RS-485. Trong khi đó, một *link* ánh xạ toàn bộ các thiết bị trường trong một đoạn MBP thành một trạm tớ duy nhất trong đoạn RS-485, không hạn chế tốc độ truyền bên đoạn RS-485.

Với MBP, các cấu trúc mạng có thể sử dụng là đường thẳng (đường trục/đường nhánh), hình sao hoặc cây. Cáp truyền thông dụng là đôi dây xoắn STP với trở đầu cuối dạng RC (100Ω và 2μF). Số lượng trạm tối đa trong một đoạn là 32, tuy nhiên số lượng thực tế phụ thuộc vào công suất bộ nạp nguồn bus. Trong khu vực nguy hiểm, công suất bộ nạp nguồn bị

<!-- PAGE pdf=154 book=139 -->
hạn chế, vì thế số lượng thiết bị trường có thể ghép nối tối đa thông thường là 8-10. Số lượng bộ lặp tối đa là 4, tức 5 đoạn mạng. Với chiều dài tối đa một đoạn mạng là 1900m, tổng chiều dài của mạng sử dụng kỹ thuật MBP có thể lên tới 9500m.

### 4.1.3 Truy nhập bus

PROFIBUS phân biệt hai loại thiết bị chính là trạm chủ (*master*) và trạm tớ (*slave*). Các trạm chủ có khả năng kiểm soát truyền thông trên bus. Một trạm chủ có thể gửi thông tin khi nó giữ quyền truy nhập bus. Một trạm chủ còn được gọi là trạm tích cực. Các trạm tớ chỉ được truy nhập bus khi có yêu cầu của trạm chủ. Một trạm tớ phải thực hiện ít dịch vụ hơn, tức xử lý giao thức đơn giản hơn so với các trạm chủ, vì vậy giá thành thường thấp hơn nhiều. Một trạm tớ còn được gọi là trạm thụ động.

Hai phương pháp truy nhập bus có thể được áp dụng độc lập hoặc kết hợp là Token-Passing và Master/Slave. Nếu áp dụng độc lập, Token-Passing thích hợp với các mạng FMS dùng ghép nối các thiết bị điều khiển và máy tính giám sát đẳng quyền, trong khi Master/Slave thích hợp với việc trao đổi dữ liệu giữa một thiết bị điều khiển với các thiết bị trường cấp dưới sử dụng mạng DP hoặc PA. Khi sử dụng kết hợp (*Hình 4.2*), nhiều trạm tích cực có thể tham gia giữ Token. Một trạm tích cực nhận được Token sẽ đóng vai trò là chủ để kiểm soát việc giao tiếp với các trạm tớ nó quản lý, hoặc có thể tự do giao tiếp với các trạm tích cực khác trong mạng.

> **[HÌNH VẼ - Hình 4.2: Cấu hình Multi-Master trong PROFIBUS]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (cấu hình nhiều trạm chủ kết hợp Token-Passing và Master/Slave).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Phía trên: mũi tên vòng lớn ghi "Vòng token logic giữa các thiết bị Master".
>   - Mũi tên hai đầu ghi "Các trạm tích cực, Master" bao trùm 3 thiết bị chủ: "PLC" (trái), "PC" (giữa), "PLC" (phải). Giữa chúng có các mũi tên rỗng PLC → PC → PLC, và từ PLC phải vòng ngược lại PLC trái (vòng token).
>   - Đường bus nằm ngang có mũi tên hai đầu ghi "PROFIBUS"; cả 3 trạm chủ đều nối xuống bus.
>   - Hàng dưới: 7 trạm tớ là các thiết bị trường (biểu tượng): van/cơ cấu chấp hành, van/cơ cấu chấp hành, động cơ (M), công tắc/cảm biến tiếp điểm, van/cơ cấu chấp hành, động cơ (M), đồng hồ đo/cảm biến. Mũi tên hai đầu phía dưới ghi "Các trạm thụ động, Slave".
>   - Các mũi tên mảnh từ từng trạm chủ chỉ xuống các trạm tớ mà nó quản lý (PLC trái → 3 trạm tớ đầu; PC → công tắc và van thứ ba; PLC phải → van thứ ba, động cơ thứ hai, đồng hồ đo).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Các trạm chủ (tích cực) chuyển Token cho nhau theo một vòng logic (Token-Passing); trạm chủ đang giữ Token đóng vai trò chủ để giao tiếp theo kiểu Master/Slave với các trạm tớ (thụ động) mà nó quản lý, hoặc giao tiếp tự do với các trạm tích cực khác. Tất cả cùng nối chung trên một đường bus PROFIBUS.

<!-- PAGE pdf=155 book=140 -->
Chính vì nhiều trạm tích cực có thể đóng vai trò là chủ, cấu hình truy nhập bus kết hợp giữa Token-Passing và Master/Slave còn được gọi là nhiều chủ (Multi-Master). Thời gian vòng lặp tối đa để một trạm tích cực lại nhận được Token có thể chỉnh được bằng tham số. Khoảng thời gian này chính là cơ sở cho việc tính toán chu kỳ thời gian của cả hệ thống.

### 4.1.4 Dịch vụ truyền dữ liệu

Các dịch vụ truyền dữ liệu thuộc lớp 2 trong mô hình OSI, hay còn gọi là lớp FDL (Fieldbus Data Link), chung cho cả FMS, DP và PA. PROFIBUS chuẩn hóa bốn dịch vụ trao đổi dữ liệu, trong đó ba thuộc phạm trù dịch vụ không tuần hoàn và một thuộc phạm trù dịch vụ tuần hoàn, cụ thể là:

- SDN (*<u>S</u>end <u>D</u>ata with <u>N</u>o Acknowledge*): Gửi dữ liệu không xác nhận
- SDA (*<u>S</u>end <u>D</u>ata with <u>A</u>cknowledge*): Gửi dữ liệu với xác nhận
- SRD (*<u>S</u>end and <u>R</u>equest <u>D</u>ata with Reply*): Gửi và yêu cầu dữ liệu
- CSRD (*<u>C</u>yclic <u>S</u>end and <u>R</u>equest <u>D</u>ata with Reply*): Gửi và yêu cầu dữ liệu tuần hoàn.

Hình thức thực hiện các dịch vụ này được minh họa trên *Hình 4.3*. Các dịch vụ không tuần hoàn thường được sử dụng để truyền các dữ liệu có tính chất bất thường, ví dụ các thông báo sự kiện, trạng thái và đặt chế độ làm việc, vì vậy còn được gọi là các dịch vụ truyền thông báo.

Dịch vụ SDN được dùng chủ yếu cho việc gửi đồng loạt (*broadcast*) hoặc gửi tới nhiều đích (*multicast*). Một trạm tích cực có thể gửi một bức điện đồng loạt tới tất cả hoặc tới một số trạm khác mà không cần cũng như không thể đòi hỏi xác nhận. Có thể lấy một vài ví dụ tiêu biểu như việc tham số hóa, cài đặt và khởi động chương trình trên nhiều trạm cùng một lúc. Để thực hiện theo các chế độ này, không cần phải gửi các bức điện tới từng địa chỉ mà chỉ cần gửi một bức điện duy nhất mang địa chỉ đặt trước là 127. Chính vì vậy, các trạm chỉ có thể nhận địa chỉ từ 0-126.

Các dịch vụ còn lại chỉ phục vụ trao đổi dữ liệu giữa hai đối tác. SDA và SRD đều là những dịch vụ trao đổi dữ liệu không tuần hoàn cần có xác nhận, trong đó với SRD bên nhận có trách nhiệm gửi kết quả đáp ứng trở lại. Hai dịch vụ này được dùng phổ biến trong việc trao đổi dữ liệu giữa trạm chủ và trạm tớ. Ví dụ máy tính điều khiển (trạm chủ) dùng SDA để thay đổi chế độ làm việc của một thiết bị trường (trạm tớ), hoặc dùng SRD

<!-- PAGE pdf=156 book=141 -->
để đòi một thiết bị trường thông báo trạng thái làm việc. Do tính chất không tuần hoàn của hai dịch vụ này, để thực hiện mỗi cuộc trao đổi dữ liệu đều phải có yêu cầu từ một lớp trên xuống tới lớp 2, thời gian xử lý giao thức tăng lên và hiệu suất truyền thông giảm đi. Chính vì vậy, hai dịch vụ này chỉ thích hợp với việc trao đổi dữ liệu không gấp lắm cũng như không tuần hoàn.

> **[HÌNH VẼ - Hình 4.3: Các dịch vụ truyền dữ liệu PROFIBUS]**
> - **Loại hình:** Sơ đồ trình tự trao đổi bức điện (giản đồ dịch vụ).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Cột trái, tiêu đề "**Dịch vụ không tuần hoàn (Truyền thông báo)**":
>     - "Gửi dữ liệu không xác nhận (SDN) (broadcast)": chỉ một mũi tên đi (trái → phải) ghi "Dữ liệu", không có mũi tên trả lời.
>     - "Gửi dữ liệu với xác nhận (SDA)": mũi tên đi ghi "Dữ liệu", nối bằng đường nét đứt tới mũi tên trả về (phải → trái) ghi "Xác nhận".
>     - "Gửi và yêu cầu dữ liệu (SRD)": mũi tên đi ghi "Dữ liệu", nối bằng đường nét đứt tới mũi tên trả về ghi "Dữ liệu".
>   - Cột phải, tiêu đề "**Dịch vụ tuần hoàn**":
>     - "Gửi và yêu cầu dữ liệu tuần hoàn (CSRD)": ba cặp mũi tên liên tiếp, mỗi cặp gồm mũi tên đi "Dữ liệu" và mũi tên trả về "Dữ liệu", lần lượt gắn nhãn "Trạm n", "Trạm n+1", "Trạm n+2"; các cặp được nối với nhau bằng đường nét đứt bên trái (mũi tên trả về của trạm trước nối sang mũi tên đi của trạm sau), thể hiện chuỗi hỏi tuần tự lặp lại.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** SDN chỉ gửi một chiều, không có xác nhận (dùng cho broadcast/multicast). SDA gửi dữ liệu và nhận lại xác nhận. SRD gửi dữ liệu và nhận lại dữ liệu đáp ứng. CSRD là dịch vụ tuần hoàn duy nhất: trạm chủ lần lượt trao đổi (gửi và yêu cầu dữ liệu) với trạm n, n+1, n+2,... theo chu kỳ đặt trước (polling).

Dịch vụ trao đổi dữ liệu tuần hoàn duy nhất (CSRD) được qui định với mục đích hỗ trợ việc trao đổi dữ liệu quá trình ở cấp chấp hành, giữa các module vào/ra phân tán, các thiết bị cảm biến và cơ cấu chấp hành với máy tính điều khiển. Dịch vụ này khác với SRD ở chỗ là chỉ cần một lần yêu cầu duy nhất từ một lớp trên xuống, sau đó các đối tác logic thuộc lớp 2 tự động thực hiện tuần hoàn theo chu kỳ đặt trước. Một trạm chủ sẽ có trách nhiệm hỏi tuần tự các trạm tớ và yêu cầu trao đổi dữ liệu theo một trình tự nhất định. Phương pháp đó được gọi là *polling*. Vì thế, dữ liệu trao đổi luôn có sẵn sàng tại lớp 2, tạo điều kiện cho các chương trình ứng dụng trao đổi dữ liệu dưới cấp trường một cách hiệu quả nhất. Khi một chương trình ứng dụng cần truy nhập dữ liệu quá trình, nó chỉ cần trao đổi với thành phần thuộc lớp 2 trong cùng một trạm mà không phải chờ thực hiện truyền thông với các trạm khác.

<!-- PAGE pdf=157 book=142 -->
Ngoài các dịch vụ trao đổi dữ liệu, lớp 2 của PROFIBUS còn cung cấp các dịch vụ quản trị mạng. Các dịch vụ này phục vụ việc đặt cấu hình, tham số hóa, đặt chế độ làm việc, đọc các thông số và trạng thái làm việc của các trạm cũng như đưa ra các thông báo sự kiện.

### 4.1.5 Cấu trúc bức điện

Một bức điện (*telegram*) trong giao thức thuộc lớp 2 của PROFIBUS được gọi là khung (*frame*). Ba loại khung có khoảng cách Hamming là 4 và một loại khung đặc biệt đánh dấu một token được qui định như sau:

- Khung với chiều dài thông tin cố định, không mang dữ liệu:

| SD1 | DA | SA | FC | FCS | ED |
|---|---|---|---|---|---|

- Khung với chiều dài thông tin cố định, mang 8 byte dữ liệu:

| SD3 | DA | SA | FC | DU | FCS | ED |
|---|---|---|---|---|---|---|

- Khung với chiều dài thông tin khác nhau, với 1-246 byte dữ liệu:

| SD2 | LE | LEr | SD2 | DA | SA | FC | DU | FCS | ED |
|---|---|---|---|---|---|---|---|---|---|

- Token:

| SD4 | DA | SA |
|---|---|---|

> **[HÌNH VẼ - Cấu trúc 4 loại khung bức điện FDL của PROFIBUS (không có số hình)]**
> - **Loại hình:** Khung bức điện (sơ đồ các ô liên tiếp từ trái sang phải).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Khung chiều dài thông tin cố định, không mang dữ liệu: `SD1`, `DA`, `SA`, `FC`, `FCS`, `ED` (6 ô).
>   - Khung chiều dài thông tin cố định, mang 8 byte dữ liệu: `SD3`, `DA`, `SA`, `FC`, `DU`, `FCS`, `ED` (7 ô).
>   - Khung chiều dài thông tin khác nhau, 1-246 byte dữ liệu: `SD2`, `LE`, `LEr`, `SD2`, `DA`, `SA`, `FC`, `DU`, `FCS`, `ED` (10 ô; byte khởi đầu SD2 xuất hiện hai lần, trước và sau LE/LEr).
>   - Token: `SD4`, `DA`, `SA` (3 ô).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Thứ tự các ô từ trái sang phải đúng như trên (byte khởi đầu SDx đứng đầu, ED đứng cuối, riêng token kết thúc bằng SA và không có FCS/ED). Ba loại khung đầu có khoảng cách Hamming là 4; token là khung đặc biệt.

Các ô DA, SA, FC và DU (nếu có) được coi là phần mang thông tin. Trừ ô DU, mỗi ô còn lại trong một bức điện đều có chiều dài 8 bit (tức một ký tự) với các ý nghĩa cụ thể như sau:

**Bảng 4.2: Ngữ nghĩa khung bức điện FDL**

| Ký hiệu | Tên đầy đủ | Ý nghĩa |
|---|---|---|
| SD1... SD4 | Start Delimiter | Byte khởi đầu, phân biệt giữa các loại khung SD1 = 10H, SD2=68H, SD3 = A2H, SD4=DCH |
| LE | Length | Chiều dài thông tin (4-249 byte) |
| LEr | Length repeated | Chiều dài thông tin nhắc lại vì lý do an toàn |
| DA | Destination Address | Địa chỉ đích (trạm nhận), từ 0-127 |
| SA | Source Address | Địa chỉ nguồn (trạm gửi), từ 0-126 |
| DU | Data Unit | Khối dữ liệu sử dụng |
| FC | Frame Control | Byte điều khiển khung |
| FCS | Frame Check Sequence | Byte kiểm soát lỗi, HD = 4 |
| ED | End Delimiter | Byte kết thúc, ED = 16H |

<!-- PAGE pdf=158 book=143 -->
Byte điều khiển khung (FC) dùng để phân biệt các kiểu bức điện, ví dụ bức điện gửi hay yêu cầu dữ liệu (*Send and/or Request*) cũng như xác nhận hay đáp ứng (*Acknowledgement/Response*). Bên cạnh đó, byte FC còn chứa thông tin về việc thực hiện hàm truyền, kiểm soát lưu thông để tránh việc mất mát hoặc gửi đúp dữ liệu cũng như thông tin kiểu trạm, trạng thái FDL.

PROFIBUS-FMS và -DP sử dụng phương thức truyền không đồng bộ, vì vậy việc đồng bộ hóa giữa bên gửi và bên nhận phải thực hiện với từng ký tự. Cụ thể, mỗi byte trong bức điện từ lớp 2 khi chuyển xuống lớp vật lý được xây dựng thành một ký tự UART dài 11 bit, trong đó một bit khởi đầu (*Start bit*), một bit chẵn lẻ (parity chẵn) và một bit kết thúc (*Stop bit*).

> **[HÌNH VẼ - Hình 4.4: Ký tự khung UART sử dụng trong PROFIBUS]**
> - **Loại hình:** Khung ký tự (cấu trúc bit của ký tự UART).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Dòng trên: "Dãy bit truyền đi" với số thứ tự bit 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11.
>   - 11 ô bit từ trái sang phải: `0`, `b1`, `b2`, `b3`, `b4`, `b5`, `b6`, `b7`, `b8`, `P`, `1`.
>   - Trên ô `b1` ghi $2^0$ / `LSB`; trên ô `b8` ghi $2^7$ / `MSB`.
>   - Chú thích: ô `0` (bit 1) là "Start bit (ST)"; ô `P` (bit 10) là "Parity bit (chẵn)"; ô `1` (bit 11) là "Stop bit (SP)".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Ký tự UART dài 11 bit: 1 bit khởi đầu có giá trị 0, tiếp theo 8 bit dữ liệu truyền từ bit thấp nhất (LSB, $2^0$) đến bit cao nhất (MSB, $2^7$), sau đó 1 bit chẵn lẻ (parity chẵn) và 1 bit kết thúc có giá trị 1. Mỗi byte của bức điện lớp 2 được chuyển thành một ký tự như vậy khi xuống lớp vật lý (truyền không đồng bộ).

Việc thực hiện truyền tuân thủ theo các nguyên tắc sau đây:

- Trạng thái bus rỗi tương ứng với mức tín hiệu của bit 1, tức mức tín hiệu thấp theo phương pháp mã hóa bit NRZ (0 ứng với mức cao).
- Trước một khung yêu cầu (*request frame*) cần một thời gian rỗi tối thiểu là 33 bit phục vụ mục đích đồng bộ hóa giữa hai bên gửi và nhận.
- Không cho phép thời gian rỗi giữa các ký tự UART của một khung.
- Với mỗi ký tự UART, bên nhận kiểm tra các bit khởi đầu, bit cuối và bit chẵn lẻ (parity chẵn). Với mỗi khung, bên nhận kiểm tra các byte SD, DA, SA, FCS, ED, LE/LEr (nếu có) cũng như thời gian rỗi trước mỗi khung yêu cầu. Nếu có lỗi, toàn bộ khung phải hủy bỏ.

Trong trường hợp gửi dữ liệu với xác nhận (SDA), bên nhận có thể dùng một ký tự duy nhất SC=E5H để xác nhận. Ký tự duy nhất SC này cũng được sử dụng để trả lời yêu cầu dữ liệu (SRD) trong trường hợp bên được yêu cầu không có dữ liệu đáp ứng.

<!-- PAGE pdf=159 book=144 -->
### 4.1.6 PROFIBUS-FMS

Mặc dù PROFIBUS-FMS không được chuẩn hóa trong IEC 61158 và một phần vì thế vai trò của nó cũng mờ nhạt dần trong các phát triển tiếp theo, ứng dụng của nó đã có một vai trò nhất định trong một số lĩnh vực công nghiệp chế tạo, lắp ráp. Sử dụng PROFIBUS-FMS là bus hệ thống, các máy tính điều khiển có thể được ghép nối theo cấu hình nhiều chủ để giao tiếp với nhau và với các thiết bị trường thông minh dưới hình thức gửi các thông báo. Ở đây, phạm vi chức năng, dịch vụ cao cấp là tính năng được coi trọng hơn so với thời gian phản ứng của hệ thống. Do đặc điểm của các ứng dụng trên cấp điều khiển và điều khiển giám sát, dữ liệu được trao đổi chủ yếu với tính chất không định kỳ.

Đối chiếu với mô hình OSI, lớp ứng dụng của PROFIBUS-FMS bao gồm hai lớp con là FMS và LLI (*Lower Layer Interface*). Bởi các lớp từ 3 đến 6 không xuất hiện ở đây, lớp LLI có vai trò thích ứng, chuyển dịch các dịch vụ giữa lớp FMS và lớp FDL (lớp 2). Giao diện giữa FMS với các quá trình ứng dụng được thực hiện bởi lớp ALI (*Application Layer Interface*).

> **[HÌNH VẼ - Hình 4.5: Kiến trúc FMS trong mô hình OSI]**
> - **Loại hình:** Mô hình lớp OSI (sơ đồ khối phân lớp).
> - **Các thành phần & nhãn chữ trong hình (từ trên xuống):**
>   - Hình elip trên cùng: "Quá trình ứng dụng".
>   - Khối `ALI`: bên trái "Thích ứng dịch vụ với FMS", bên phải "Thích ứng các dịch vụ với ứng dụng".
>   - Nhãn "Lớp 7" bên trái, gồm hai khối:
>     - Khối `FMS`: bên trái "Tạo các khối DL giao thức (PDU)", bên phải "Diễn giải các PDU".
>     - Khối `LLI`: bên trái "Chuyển dịch sang các dịch vụ FDL", bên phải "Chuyển dịch sang các dịch vụ FMS".
>   - Nhãn "Lớp 1 / 2" bên trái: khối "Lớp vật lý và lớp liên kết dữ liệu".
>   - Khối dọc bên phải trải dài từ FMS xuống lớp 1/2: "Quản trị mạng (FMA)".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Mũi tên rỗng hướng xuống ở cột trái (Quá trình ứng dụng → ALI → FMS/LLI → Lớp 1/2) biểu diễn chiều gửi: thích ứng dịch vụ với FMS, tạo PDU, chuyển dịch sang dịch vụ FDL. Mũi tên rỗng hướng lên ở cột phải (Lớp 1/2 → LLI/FMS → ALI → Quá trình ứng dụng) biểu diễn chiều nhận: chuyển dịch sang dịch vụ FMS, diễn giải PDU, thích ứng dịch vụ với ứng dụng. Lớp 7 gồm hai lớp con FMS và LLI; ALI nằm giữa lớp 7 và quá trình ứng dụng; quản trị mạng FMA song song với các lớp FMS, LLI và lớp 1/2.

FMS (*Fieldbus Message Specification*) thực chất là một tập con của MMS (*Manufacturing Message Specification*), một chuẩn giao thức và dịch vụ lớp 7 theo mô hình OSI cho kiểu giao tiếp hướng thông báo (*message-oriented communication*) được áp dụng rộng rãi trong công

<!-- PAGE pdf=160 book=145 -->
nghiệp. Cũng như các giao thức khác, FMS không chỉ chuẩn hóa ý nghĩa của các thông báo (ngữ nghĩa), mà còn cả cấu trúc bức điện của các thông báo (cú pháp).

#### Giao tiếp hướng đối tượng

PROFIBUS-FMS cho phép thực hiện các hoạt động giao tiếp hướng đối tượng theo cơ chế Client/Server. Ở đây, ý nghĩa của phương thức hướng đối tượng là quan điểm thống nhất trong giao tiếp dữ liệu, không phụ thuộc vào các đặc điểm của nhà sản xuất thiết bị hay của lĩnh vực ứng dụng cụ thể.

Các phần tử có thể truy nhập được từ một trạm trong mạng, đại diện cho các đối tượng thực hay các biến quá trình được gọi là các đối tượng giao tiếp. Ví dụ, giá trị đo của một cảm biến nhiệt hoặc trạng thái logic của một van đóng/mở có thể được đại diện qua các đối tượng giao tiếp tương ứng. Các thành viên trong mạng giao tiếp thông qua các đối tượng này.

Việc truy nhập các đối tượng có thể thực hiện theo nhiều cách khác nhau. Phương pháp hiệu quả nhất là sử dụng chỉ số đối tượng (*object index*), còn gọi là phương pháp định địa chỉ logic. Chỉ số có thể coi là căn cước của một đối tượng nội trong một thành viên của mạng, được biểu diễn bằng một số thứ tự 16 bit. Nhờ vậy, các khung thông báo sẽ có chiều dài ngắn nhất so với các phương pháp khác. Một khả năng thứ hai là truy nhập thông qua tên hình thức (nhãn) của đối tượng, hay còn gọi là *tag*. Mỗi đối tượng có một tên hình thức phân biệt thống nhất. Phương pháp này thể hiện ưu điểm ở tính trực quan, dễ theo dõi trong quá trình thực hiện một dự án.

#### Thiết bị trường ảo (VFD)

Thiết bị trường ảo (*Virtual Field Device, VFD*) là một mô hình trừu tượng, mô tả các dữ liệu, cấu trúc dữ liệu và đặc tính của một thiết bị tự động hóa dưới giác độ của một đối tác giao tiếp. Một đối tượng VFD chứa tất cả các đối tượng giao tiếp và danh mục mô tả các đối tượng mà các đối tác giao tiếp có thể truy nhập qua các dịch vụ. Một đối tượng VFD được sắp xếp tương ứng với đúng một quá trình ứng dụng.

Một thiết bị thực có thể chứa nhiều đối tượng VFD, trong đó địa chỉ của mỗi đối tượng VFD được xác định qua các điểm đầu cuối giao tiếp của nó. Việc mô tả một đối tượng VFD được qui định chặt chẽ trong chuẩn EN 50170.

<!-- PAGE pdf=161 book=146 -->
#### Mô tả đối tượng

Mỗi đối tượng giao tiếp được mô tả thông qua các thuộc tính. Bản thân các cấu trúc mô tả đối tượng cũng chính là các đối tượng ngầm hiểu, được định nghĩa thống nhất trong chuẩn cho mỗi kiểu đối tượng. Dưới đây là một ví dụ cấu trúc mô tả các đối tượng biến đơn giản (*simple variable*).

| Chỉ số (index) | Mã ĐT (object code) | Các thuộc tính khác (further object attributes) | ĐC thực của ĐT (real object address) | Tên (name) | Mở rộng (extension) |
|---|---|---|---|---|---|

Mỗi thiết bị tham gia mạng được tạo đặt một danh mục đối tượng (*Object Dictionary, OD*), trong tất cả các đối tượng do nhà sản xuất thiết bị định nghĩa bổ sung mà có thể truy nhập được từ các trạm khác cần được mô tả. Danh mục đối tượng của chính thiết bị được gọi là OD nguồn (*Source OD*). Bên cạnh đó, một đối tác của thiết bị cũng chứa một bản sao OD của OD nguồn, được gọi là OD từ xa (*Remote OD*).

Các đối tượng giao tiếp FMS được định nghĩa thuộc một trong các kiểu được liệt kê dưới đây.

- Biến: Có thể là biến đơn giản (*simple variable*), mảng (*array*) hoặc cấu trúc (*record*).
- Danh sách biến (*variable list*): Có thể được tạo ra và bổ sung các biến trong khi chương trình ứng dụng chạy.
- Sự kiện (*event*): Đại diện cho các thông báo, cảnh báo.
- Miền nhớ (*domain*): Chỉ một vùng nhớ có liên kết logic, chứa mã chương trình hoặc dữ liệu.
- Gọi chương trình (*program invocation*): Bao gồm nhiều domain chứa các phần mã chương trình, các dữ liệu và tham số của một chương trình.

Các biến, sự kiện và miền nhớ được xếp vào nhóm kiểu đối tượng tĩnh bởi chúng được tạo ra trước khi chương trình ứng dụng chạy. Các đối tượng thuộc một trong hai kiểu còn lại (*variable list* và *program invocation*) được gọi là đối tượng động, có thể được tạo ra trong khi chương trình ứng dụng chạy.

Để mô tả thuộc tính các đối tượng, PROFIBUS-FMS qui định một số kiểu dữ liệu chuẩn, được liệt kê trong bảng 4.3. Bên cạnh các kiểu dữ liệu chuẩn này đó, người sử dụng có thể tự định nghĩa các kiểu dẫn xuất riêng.

<!-- PAGE pdf=162 book=147 -->
**Bảng 4.3: Các kiểu dữ liệu chuẩn trong FMS**

| Chỉ số | Kiểu dữ liệu | Chiều dài (byte) | Mô tả |
|---|---|---|---|
| 1 | Boolean | 1 | Kiểu bool, giá trị 0 hoặc 1 |
| 2 | Integer8 | 1 | Kiểu nguyên có dấu 8 bit |
| 3 | Integer16 | 2 | Kiểu nguyên có dấu 16 bit |
| 4 | Integer32 | 4 | Kiểu nguyên có dấu 32 bit |
| 5 | Unsigned8 | 1 | Kiểu nguyên dương 8 bit |
| 6 | Unsigned16 | 2 | Kiểu nguyên dương 16 bit |
| 7 | Unsigned32 | 4 | Kiểu nguyên dương 32 bit |
| 8 | Floating Point | 4 | Số thực dấu phảy động theo chuẩn IEEE |
| 9 | Visible String | N | Chuỗi các ký tự in được |
| 10 | Octet String | N | Chuỗi các byte |
| 11 | Date | 7 | Ngày tháng |
| 12 | Time of Day | 4 hoặc 6 | Thời gian trong ngày |
| 13 | Time Difference | 4 hoặc 6 | Khoảng thời gian |
| 14 | Bit String | N | Chuỗi bit |

#### Quan hệ giao tiếp

Ngoại trừ các hình thức gửi đồng loạt (*broadcast* và *multicast*), việc trao đổi thông tin trong FMS luôn được thực hiện giữa hai đối tác truyền thông dưới hình thức có nối theo cơ chế Client/Server. Một client được hiểu là một chương trình ứng dụng (nói chính xác hơn là một quá trình ứng dụng) gửi yêu cầu để truy nhập các đối tượng. Còn một server chính là một chương trình cung cấp các dịch vụ truyền thông thông qua các đối tượng. Mối quan hệ giao tiếp giữa một client và một server được gọi là một kênh logic. Về nguyên tắc, một chương trình ứng dụng có thể đóng cả hai vai trò là client và server.

Mỗi thành viên trong mạng có thể đồng thời có nhiều quan hệ giao tiếp với cùng một thành viên khác, hoặc với các thành viên khác nhau. Mỗi quan hệ giao tiếp được mô tả bởi một số các thông số trong một *communication reference* (CR), bao gồm địa chỉ trạm đối tác (*remote addresss*), điểm truy nhập dịch vụ (*service access point*, SAP), các loại dịch vụ được hỗ trợ và chiều dài các bộ nhớ đệm.

<!-- PAGE pdf=163 book=148 -->
> **[HÌNH VẼ - Hình 4.6: Các kiểu quan hệ giao tiếp PROFIBUS]**
> - **Loại hình:** Sơ đồ phân loại dạng cây.
> - **Các thành phần & nhãn chữ trong hình:** "Quan hệ giao tiếp" (gốc); "Có nối", "Không nối" (cấp 2); "Master/Master", "Master/Slave", "Broadcast", "Multicast" (cấp 3); "Không tuần hoàn", "Tuần hoàn" (cấp 4); nhãn trên mũi tên "Slave chủ động", "Slave không chủ động".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:**
>   - Quan hệ giao tiếp chia thành hai loại: Có nối và Không nối.
>   - Có nối gồm Master/Master và Master/Slave. Không nối gồm Broadcast và Multicast.
>   - Master/Master → Không tuần hoàn.
>   - Master/Slave → Không tuần hoàn (mũi tên chéo, nhãn "Slave chủ động").
>   - Master/Slave → Tuần hoàn (mũi tên thẳng xuống, nhãn "Slave không chủ động").

Mỗi CR phải được người sử dụng định nghĩa trong quá trình thực hiện dự án, trước khi mạng đưa vào hoạt động. Tất cả các CR của một thành viên cần được đưa vào một danh sách quan hệ giao tiếp (*communication relationship list*, CRL). Trước khi hai đối tác thực hiện truyền thông chúng phải tạo một kênh tương ứng. Khi đó các thông số định nghĩa trong CR sẽ được hai bên kiểm tra để khẳng định tính tương thích.

#### Dịch vụ truyền thông

Với mục đích hỗ trợ nhiều thể loại ứng dụng mạng khác nhau PROFIBUS-FMS chuẩn hóa một loạt các dịch vụ, có thể chia thành hai phạm trù là các dịch vụ ứng dụng và các dịch vụ quản trị. Các hàm dịch vụ được mô tả tóm tắt trong bảng 4.4.

Các dịch vụ ứng dụng bao gồm:

- *Variable Access*: Truy nhập dữ liệu
- *Program Invocation*: Đối tượng chương trình, liên kết các domain thành một chương trình và kiểm soát các hoạt động của chương trình
- *Domain Management*: Quản lý miền nhớ, truyền nạp và quản lý các vùng nhớ có liên kết logic
- *Event Management*: Hỗ trợ xử lý sự kiện (kiểm soát bởi các chương trình ứng dụng).

<!-- PAGE pdf=164 book=149 -->
**Bảng 4.4: Tóm tắt các dịch vụ FMS**

| Dịch vụ | Hàm dịch vụ | Mô tả tóm tắt |
|---|---|---|
| Context Management | Initiate | Khởi tạo nối giữa hai đối tác |
| Context Management | Abort | Ngắt nối giữa hai đối tác |
| Context Management | Reject | Bác bỏ một dịch vụ hoặc PDU không hợp lệ |
| VFD-Support | Status | Đọc trạng thái một thiết bị hoặc một ứng dụng |
| VFD-Support | UnsolicitedStatus | Báo cáo trạng thái một cách tự phát |
| VFD-Support | Identity | Đọc thông tin nhà sản xuất, kiểu và đời thiết bị |
| Object List Management | GetOD | Đọc một hoặc nhiều mô tả đối tượng từ OD |
| Object List Management | InitiatePutOD | Chuẩn bị truyền nạp OD xuống server |
| Object List Management | PutOD | Truyền nạp mô tả đối tượng xuống server |
| Object List Management | TerminatePutOD | Kết thúc truyền nạp mô tả đối tượng |
| Domain Management | InitiateDownloadSequence | Chuẩn bị truyền nạp dữ liệu xuống domain |
| Domain Management | DownloadSegment | Truyền nạp một khối dữ liệu xuống |
| Domain Management | TerminateDownloadSequence | Kết thúc truyền nạp dữ liệu xuống |
| Domain Management | RequestDomainDownload | Server yêu cầu truyền nạp dữ liệu xuống |
| Domain Management | InitiateUploadSequence | Chuẩn bị truyền nạp dữ liệu từ domain lên |
| Domain Management | UploadSegment | Truyền nạp một khối dữ liệu lên |
| Domain Management | TerminateUploadSegment | Kết thúc truyền nạp dữ liệu lên |
| Domain Management | RequestDomainUpload | Server yêu cầu truyền nạp dữ liệu lên |
| Program Invocation | CreateProgramInvocation | Phối hợp các domain thành một chương trình |
| Program Invocation | DeleteProgramInvocation | Xóa một đối tượng chương trình |
| Program Invocation | Start | Reset và khởi động một chương trình |
| Program Invocation | Stop | Dừng một chương trình |
| Program Invocation | Resume | Tiếp tục một chương trình bị dừng |
| Program Invocation | Reset | Reset một chương trình |
| Program Invocation | Kill | Kết thúc và đóng hẳn chương trình |
| Variable Access | Read | Đọc giá trị một biến |
| Variable Access | Write | Ghi giá trị một biến |
| Variable Access | ReadWithType | Đọc giá trị và kiểu một biến |
| Variable Access | WriteWithType | Ghi giá trị và kiểu một biến |
| Variable Access | PhysRead | Đọc một đối tượng truy nhập vật lý (vùng nhớ) |
| Variable Access | PhysWrite | Ghi một đối tượng truy nhập vật lý (vùng nhớ) |
| Variable Access | InformationReport | Gửi đồng loạt giá trị một biến |
| Variable Access | InformationReportWithType | Gửi đồng loạt giá trị và kiểu một biến |
| Variable Access | DefineVariableList | Phối hợp các biến thành một danh sách |
| Variable Access | DeleteVariableList | Xóa bỏ một danh sách biến |

<!-- PAGE pdf=165 book=150 -->
**Bảng 4.4 (tiếp): Tóm tắt các dịch vụ FMS**

| Dịch vụ | Hàm dịch vụ | Mô tả tóm tắt |
|---|---|---|
| Event Management | EventNofification | Gửi báo cáo sự kiện |
| Event Management | EventNofificationWithType | Gửi báo cáo sự kiện kèm theo kiểu |
| Event Management | AcknowledgeEventNotification | Xác nhận báo cáo sự kiện |
| Event Management | AlterEventConditionMonitoring | Thay đổi cho/không cho gửi báo cáo sự kiện |

Các dịch vụ quản lý gồm có:

- *VFD Support*: Hỗ trợ thiết bị ảo, cung cấp thông tin về các thiết bị trường thông qua đối tượng thiết bị trường ảo VFD (*Virtual Field Device*)
- *Object List Management*: Quản lý danh mục các đối tượng
- *Context Management*: Quản lý ngữ cảnh, có nghĩa là quản lý các mối liên kết (tạo nối, ngắt nối).

### 4.1.7 PROFIBUS-DP

PRFIBUS-DP được phát triển nhằm đáp ứng các yêu cầu cao về tính năng thời gian trong trao đổi dữ liệu dưới cấp trường, ví dụ giữa thiết bị điều khiển khả trình hoặc máy tính cá nhân công nghiệp với các thiết bị trường phân tán như I/O, các thiết bị đo, truyền động và van. Việc trao đổi dữ liệu ở đây chủ yếu được thực hiện tuần hoàn theo cơ chế chủ/tớ. Các dịch vụ truyền thông cần thiết được định nghĩa qua các chức năng DP cơ sở theo chuẩn EN 50 170. Bên cạnh đó, DP còn hỗ trợ các dịch vụ truyền thông không tuần hoàn, phục vụ tham số hóa, vận hành và chẩn đoán các thiết bị trường thông minh.

Đối chiếu với mô hình OSI, PROFIBUS-DP chỉ thực hiện các lớp 1 và 2 vì lý do hiệu suất xử lý giao thức và tính năng thời gian. Tuy nhiên, DP định nghĩa phía trên lớp 7 một lớp ánh xạ liên kết với lớp 2 gọi là DDLM (*Direct Data Link Mapper*) cũng như một lớp giao diện sử dụng (*User Interface Layer*) chứa các hàm DP cơ sở và các hàm DP mở rộng. Trong khi các hàm DP cơ sở chủ yếu phục vụ trao đổi dữ liệu tuần hoàn, thời gian thực, các hàm DP mở rộng cung cấp các dịch vụ truyền dữ liệu không định kỳ như tham số thiết bị, chế độ vận hành và thông tin chẩn đoán.

Với các phát triển mới gần đây, PROFIBUS-DP được coi là *kỹ thuật truyền thông*, là *giao thức truyền thông* duy nhất trong công nghệ

<!-- PAGE pdf=166 book=151 -->
PROFIBUS. Giao thức PROFIBUS-DP được chia thành ba phiên bản với các ký hiệu DP-V0, DP-V1 và DP-V2.

Phiên bản DP-V0 qui định các chức năng DP cơ sở, bao gồm:

- Trao đổi dữ liệu tuần hoàn
- Chẩn đoán trạm, module và kênh
- Hỗ trợ đặt cấu hình với tập tin GSD.

Phiên bản DP-V1 bao gồm các chức năng của DP-V0 và các chức năng DP mở rộng, trong đó có:

- Trao đổi dữ liệu không tuần hoàn giữa PC hoặc PLC với các trạm tớ
- Tích hợp khả năng cấu hình với các kỹ thuật hiện đại EDD (*Electronic Device Description*) và FDT (*Field Device Tool*)
- Các khối chức năng theo chuẩn IEC 61131-3
- Giao tiếp an toàn (*PROFIsafe*)
- Hỗ trợ cảnh báo và báo động.

Phiên bản DP-V2 mở rộng DP-V1 với các chức năng sau đây:

- Trao đổi dữ liệu giữa các trạm tới theo cơ chế chào hàng/đặt hàng (*publisher/subscriber*)
- Chế độ giao tiếp đẳng thời
- Đồng bộ hóa đồng hồ và đóng dấu thời gian
- Hỗ trợ giao tiếp qua giao thức HART
- Truyền nạp các vùng nhớ lên và xuống
- Khả năng dự phòng.

Các phiên bản DP được mô tả chi tiết trong chuẩn IEC 61158. Phần dưới đây chỉ giới thiệu một cách sơ lược các điểm quan trọng.

#### Cấu hình hệ thống và kiểu thiết bị

PROFIBUS-DP cho phép sử dụng cấu hình một trạm chủ (Mono-Master) hoặc nhiều trạm chủ (Multi-Master). Cấu hình hệ thống định nghĩa số trạm, gán các địa chỉ trạm cho các địa chỉ vào/ra, tính nhất quán dữ liệu vào/ra, khuôn dạng các thông báo chẩn đoán và các tham số bus sử dụng. Trong cấu hình nhiều chủ, tất cả các trạm chủ đều có thể đọc ảnh dữ liệu đầu vào/ra của các trạm tớ. Tuy nhiên, duy nhất một trạm chủ được quyền ghi dữ liệu đầu ra.

<!-- PAGE pdf=167 book=152 -->
Tùy theo phạm vi chức năng, kiểu dịch vụ thực hiện, người ta phân biệt các kiểu thiết bị DP như sau:

- Trạm chủ DP cấp 1 (*DP-Master Class 1*, DPM1): Các thiết bị thuộc kiểu này trao đổi dữ liệu với các trạm tớ theo một chu trình được qui định. Thông thường, đó là các bộ điều khiển trung tâm, ví dụ PLC hoặc PC, hoặc các module thuộc bộ điều khiển trung tâm.
- Trạm chủ DP cấp 2 (*DP-Master Class 2*, DPM2): Các máy lập trình, công cụ cấu hình và vận hành, chẩn đoán hệ thống bus. Bên cạnh các dịch vụ của cấp 1, các thiết bị này còn cung cấp các hàm đặc biệt phục vụ đặt cấu hình hệ thống, chẩn đoán trạng thái, truyền nạp chương trình,v.v...
- Trạm tớ DP (*DP-Slave*): Các thiết bị tớ không có vai trò kiểm soát truy nhập bus, vì vậy chỉ cần thực hiện một phần nhỏ các dịch vụ so với một trạm chủ. Thông thường, đó là các thiết bị vào/ra hoặc các thiết bị trường (truyền động, HMI, van, cảm biến) hoặc các bộ điều khiển phân tán. Một bộ điều khiển PLC (với các vào/ra tập trung) cũng có thể đóng vai trò là một trạm tớ thông minh.

Trong thực tế, một thiết bị có thể thuộc một kiểu riêng biệt nói trên, hoặc phối hợp chức năng của hai kiểu. Ví dụ, một thiết bị có thể phối hợp chức năng của DPM1 với DPM2, hoặc trạm tớ với DPM1.

Việc đặt cấu hình hệ thống được thực hiện bằng các công cụ (phần mềm). Thông thường, một công cụ cấu hình cho phép người sử dụng bổ sung và tham số hóa nhiều loại thiết bị của cùng một nhà sản xuất một cách tương đối đơn giản, bởi các thông tin tính năng cần thiết của các thiết bị này đã được đưa vào cơ sở dữ liệu của công cụ cấu hình. Còn với thiết bị của các hãng khác, công cụ cấu hình đòi hỏi tập tin mô tả đi kèm, gọi là tập tin GSD (*Geräte-stammdaten*).

#### Đặc tính vận hành hệ thống

Chuẩn DP mô tả chi tiết đặc tính vận hành hệ thống để đảm bảo tính tương thích và khả năng thay thế lẫn nhau của các thiết bị. Trước hết, đặc tính vận hành của hệ thống được xác định qua các trạng thái hoạt động của các thiết bị chủ:

- STOP: Không truyền dữ liệu sử dụng giữa trạm chủ và trạm tớ, chỉ có thể chẩn đoán và tham số hóa.

<!-- PAGE pdf=168 book=153 -->
- CLEAR: Trạm chủ đọc thông tin đầu vào từ các trạm tớ và giữ các đầu ra ở giá trị an toàn
- OPERATE: Trạm chủ ở chế độ trao đổi dữ liệu đầu vào và đầu ra tuần hoàn với các trạm tớ. Trạm chủ cũng thường xuyên gửi thông tin trạng thái của nó tới các trạm tớ sử dụng lệnh gửi đồng loạt vào các khoảng thời gian đặt trước.

Các hàm DP cơ sở cho phép đặt trạng thái làm việc cho hệ thống. Phản ứng của hệ thống đối với một lỗi xảy ra trong quá trình truyền dữ liệu của trạm chủ (ví dụ khi một trạm tớ có sự cố) được xác định bằng tham số cấu hình "auto-clear". Nếu tham số này được chọn đặt, trạm chủ sẽ đặt đầu ra cho tất cả các trạm tớ của nó về trạng thái an toàn trong trường hợp một trạm tớ có sự cố, sau đó trạm chủ sẽ tự chuyển về trạng thái CLEAR. Nếu tham số này không được đặt, trạm chủ sẽ vẫn tiếp tục giữ ở trạng thái OPERATE.

#### Trao đổi dữ liệu tuần hoàn

Trao đổi dữ liệu giữa trạm chủ và các trạm tớ gán cho nó được thực hiện tự động theo một trình tự qui định sẵn. Khi đặt cấu hình hệ thống bus, người sử dụng định nghĩa các trạm tớ cho một thiết bị DPM1, qui định các trạm tớ tham gia và các trạm tớ không tham gia trao đổi dữ liệu tuần hoàn.

Trước khi thực hiện trao đổi dữ liệu tuần hoàn, trạm chủ chuyển thông tin cấu hình và các tham số đã được đặt xuống các trạm tớ. Mỗi trạm tớ sẽ kiểm tra các thông tin về kiểu thiết bị, khuôn dạng và chiều dài dữ liệu, số lượng các đầu vào/ra. Chỉ khi thông tin cấu hình đúng với cấu hình thực của thiết bị và các tham số hợp lệ thì nó mới bắt đầu thực hiện trao đổi dữ liệu tuần hoàn với trạm chủ.

Trong mỗi chu kỳ, trạm chủ đọc các thông tin đầu vào lần lượt từ các trạm tớ lên bộ nhớ đệm cũng như đưa các thông tin đầu ra từ bộ nhớ đệm xuống lần lượt các trạm tớ theo một trình tự qui định sẵn trong danh sách (*polling list*). Mỗi trạm tớ cho phép truyền tối đa 246 Byte dữ liệu đầu vào và 246 Byte dữ liệu đầu ra. Nguyên tắc trao đổi dữ liệu tuần hoàn chủ/tớ được minh họa trên *Hình 4.7*.

Với mỗi trạm tớ, trạm chủ gửi một khung yêu cầu và chờ đợi một khung đáp ứng (bức điện trả lời hoặc xác nhận). Thời gian trạm chủ cần để xử lý một lượt danh sách hỏi tuần tự chính là chu kỳ bus. Đương nhiên,

<!-- PAGE pdf=169 book=154 -->
chu kỳ bus cần phải nhỏ hơn chu kỳ vòng quét của chương trình điều khiển. Thực tế, thời gian cần thiết để truyền 512 bit dữ liệu đầu vào và 512 bit dữ liệu đầu ra với 32 trạm và với tốc độ truyền 12Mbit/s nhỏ hơn 2ms.

> **[HÌNH VẼ - Hình 4.7: Nguyên tắc trao đổi dữ liệu tuần hoàn Master/Slave]**
> - **Loại hình:** Sơ đồ khối nguyên tắc trao đổi dữ liệu.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Khung lớn bên trái "DP-Master" chứa bộ nhớ đệm chia theo từng trạm tớ: "Slave 1", "Slave 2", ..., "Slave n"; mỗi trạm có hai ô "Dữ liệu đầu ra" (trên) và "Dữ liệu đầu vào" (dưới).
>   - Mũi tên vòng khép kín bên trái các ô, nhãn dọc "danh sách hỏi tuần tự" (polling list).
>   - Bên phải: các khối trạm tớ "Slave 1" ... "Slave n" (nối bằng đường chấm dọc), mỗi khối có hai ô "Dữ liệu đầu ra" và "Dữ liệu đầu vào".
>   - Nhãn mũi tên: "yêu cầu", "đáp ứng".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Với mỗi Slave, mũi tên "yêu cầu" đi từ ô Dữ liệu đầu ra của DP-Master sang ô Dữ liệu đầu ra của Slave tương ứng (trạm chủ đưa dữ liệu đầu ra xuống trạm tớ); mũi tên "đáp ứng" đi từ ô Dữ liệu đầu vào của Slave về ô Dữ liệu đầu vào trong DP-Master (trạm tớ trả dữ liệu đầu vào lên bộ nhớ đệm của trạm chủ). Trạm chủ lần lượt hỏi Slave 1, Slave 2, ..., Slave n theo danh sách hỏi tuần tự, sau Slave n quay vòng lại Slave 1 (trao đổi dữ liệu tuần hoàn).

Mô hình DP-Slave hỗ trợ cấu trúc kiểu module của các thành viên. Mỗi module được xếp một số thứ tự khe cắm bắt đầu từ 1, riêng module có số thứ tự khe cắm 0 phục vụ việc truy nhập toàn bộ dữ liệu của thiết bị. Toàn bộ dữ liệu vào/ra của các module được chuyển chung trong một khối dữ liệu sử dụng của trạm tớ. Giao tiếp dữ liệu được giám sát bởi cả hai bên trạm chủ và trạm tớ. Bên trạm tớ sử dụng cảnh giới (*watchdog*) để giám sát việc giao tiếp với trạm chủ và sẽ đặt đầu ra về một giá trị an toàn, nếu nội trong một khoảng thời gian qui định không có dữ liệu từ trạm chủ đưa xuống.

#### Đồng bộ hóa dữ liệu vào/ra

Trong các giải pháp điều khiển sử dụng bus trường, một trong những vấn đề cần phải giải quyết là việc đồng bộ hóa các đầu vào và đầu ra. Một thiết bị chủ có thể đồng bộ hóa việc đọc các đầu vào cũng như đặt các đầu ra qua các bức điện gửi đồng loạt. Một trạm chủ có thể gửi đồng loạt

<!-- PAGE pdf=170 book=155 -->
(*broadcast, multicast*) lệnh điều khiển để đặt chế độ đồng bộ cho một nhóm trạm tớ như sau:

- Lệnh SYNC: Đưa một nhóm trạm tớ về chế độ đồng bộ hóa đầu ra. Ở chế độ này, đầu ra của tất cả các trạm tớ trong nhóm được giữ nguyên ở trạng thái hiện tại cho tới khi nhận được lệnh SYNC tiếp theo. Trong thời gian đó, dữ liệu đầu ra được lưu trong vùng nhớ đệm và chỉ được đưa ra sau khi (đồng loạt) nhận được lệnh SYNC tiếp theo. Lệnh UNSYNC sẽ đưa các trạm tớ về chế độ bình thường (đưa đầu ra tức thì).
- Lệnh FREEZE: Đưa một nhóm các trạm tớ về chế độ đồng bộ hóa đầu vào. Ở chế độ này, tất cả các trạm tớ trong nhóm được chỉ định không được phép cập nhật vùng nhớ đệm dữ liệu đầu vào, cho tới khi (đồng loạt) nhận được lệnh FREEZE tiếp theo. Trong thời gian đó trạm chủ vẫn có thể đọc giá trị đầu vào (không thay đổi) từ vùng nhớ đệm của các trạm tớ. Lệnh UNFREEZE sẽ đưa các trạm tớ về chế độ bình thường (đọc đầu vào tức thì).

#### Tham số hóa và chẩn đoán hệ thống

Trong trường hợp có thông tin chẩn đoán, ví dụ báo cáo trạng thái vượt ngưỡng hay các báo động khác, một DP-Slave có thể thông báo cho trạm chủ của nó qua bức điện trả lời. Nhận được thông báo, trạm chủ sẽ có trách nhiệm tra hỏi trạm tớ liên quan về các chi tiết thông tin chẩn đoán.

Để thực hiện truyền nạp các bộ tham số hoặc đọc các tập dữ liệu tương đối lớn, PROFIBUS-DP cung cấp các dịch vụ không tuần hoàn là DDLM_Read và DDLM_Write. Trong mỗi chu kỳ bus, trạm chủ chỉ cho phép thực hiện được một dịch vụ. Tốc độ trao đổi dữ liệu tuần hoàn vì thế không bị ảnh hưởng đáng kể. Dữ liệu không tuần hoàn được định địa chỉ qua số thứ tự của khe cắm và chỉ số của tập dữ liệu thuộc khe cắm đó. Mỗi khe cắm cho phép truy nhập tối đa là 256 tập dữ liệu.

Các hàm chẩn đoán của DP cho phép định vị lỗi một cách nhanh chóng. Các thông tin chẩn đoán được truyền qua bus và thu thập tại trạm chủ. Các thông báo này được phân chia thành ba cấp:

- Chẩn đoán trạm: Các thông báo liên quan tới trạng thái hoạt động chung của cả trạm, ví dụ tình trạng quá nhiệt hoặc sụt áp
- Chẩn đoán module: Các thông báo này chỉ thị lỗi nằm ở một khoảng vào/ra nào đó của một module

<!-- PAGE pdf=171 book=156 -->
- Chẩn đoán kênh: Trường hợp này, nguyên nhân của lỗi nằm ở một bit vào/ra (một kênh vào/ra) riêng biệt.

Ngoài ra, phiên bản DP-V1 còn mở rộng thêm hai loại thông báo chẩn đoán nữa là:

- Thông báo cảnh báo/báo động liên quan tới các biến quá trình, trạng thái cập nhật dữ liệu và các sự kiện tháo/lắp module thiết bị.
- Thông báo trạng thái phục vụ mục đích bảo trì phòng ngừa, đánh giá thống kê số liệu,...

#### Giao tiếp trực tiếp giữa các trạm tớ (DXB)

Trao đổi dữ liệu giữa các trạm tớ là một yêu cầu thiết thực đối với cấu trúc điều khiển phân tán thực sự sử dụng các thiết bị trường thông minh. Như ta đã biết, cơ chế giao tiếp chủ-tớ thuần túy làm giảm hiệu suất trao đổi dữ liệu cho trường hợp này. Chính vì thế, phiên bản DP-V2 đã bổ sung một cơ chế trao đổi dữ liệu trực tiếp theo kiểu chào hàng/đặt hàng giữa các trạm tớ.

Như trên *Hình 4.8* minh họa, một trạm tớ (ví dụ một cảm biến) có thể đóng vai trò là "nhà xuất bản" hay "nhà cung cấp" dữ liệu. Khối dữ liệu sẽ được gửi đồng loạt tới tất cả các trạm tớ (ví dụ một van điều khiển, một biến tần) đã đăng ký với vai trò "người đặt hàng" mà không cần đi qua trạm chủ. Với cơ chế này, không những hiệu suất sử dụng đường truyền được nâng cao, mà tính năng đáp ứng của hệ thống còn được cải thiện rõ rệt. Điều này đặc biệt quan trọng đối với các ứng dụng đòi hỏi tính năng thời gian thực ngặt nghèo, hoặc đối với các ứng dụng sử dụng kỹ thuật truyền dẫn tốc độ thấp (ví dụ MBP).

> **[HÌNH VẼ - Hình 4.8: Giao tiếp trực tiếp giữa các trạm tớ]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (luồng dữ liệu DXB - Data eXchange Broadcast)
> - **Các thành phần & nhãn chữ trong hình:**
>   - Phía trên: khối `DP Master Cấp 1` (tô nền xám), nối xuống đường bus nằm ngang.
>   - Phía dưới bus: ba khối trạm tớ từ trái sang phải: `DP Slave (chào hàng)`, `DP Slave (đặt hàng)`, `DP Slave (đặt hàng)`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:**
>   - Cả 4 thiết bị nối vào cùng một đường bus.
>   - Đường nét đứt xuất phát từ `DP Slave (chào hàng)` (bên trái) đi lên chạy dọc theo bus, rồi rẽ xuống với mũi tên chỉ vào hai trạm `DP Slave (đặt hàng)` (giữa và phải); đồng thời có mũi tên nét đứt hướng lên tới `DP Master Cấp 1`.
>   - Ý nghĩa: trạm tớ chào hàng (nhà cung cấp dữ liệu, ví dụ cảm biến) gửi dữ liệu đồng loạt tới trạm chủ và trực tiếp tới các trạm tớ đặt hàng (ví dụ van, biến tần) mà không cần đi qua trạm chủ.

<!-- PAGE pdf=172 book=157 -->
#### Chế độ đẳng thời

Đối với một số ứng dụng như điều khiển truyền động điện, điều khiển chuyển động, cơ chế giao tiếp theo kiểu hỏi tuần tự hoặc giao tiếp trực tiếp tớ-tớ chưa thể đáp ứng được đòi hỏi cao về tính năng thời gian thực. Vì vậy, phiên bản DP-V2 bổ sung chế độ đẳng thời (*isochronous mode*), cho phép thực hiện giao tiếp theo cơ chế chủ/tớ kết hợp với TDMA. Nhờ một thông báo điều khiển toàn cục gửi đồng loạt, toàn bộ các trạm trong mạng được đồng bộ hóa thời gian với độ chính xác tới micro-giây. Việc giao tiếp được thực hiện theo một lịch trình đặt trước, không phụ thuộc vào tải tức thời trên bus. Do hạn chế được độ rung (*jitter*), cơ chế này cho phép phối hợp hoạt động một cách chặt chẽ và nhịp nhàng giữa các trạm trên bus. Một ví dụ ứng dụng tiêu biểu là bài toán điều khiển chuyển động, trong đó trạm chủ đóng vai trò bộ điều khiển vị trí và một số trạm tớ là các biến tần với chức năng điều khiển tốc độ động cơ.

### 4.1.8 PROFIBUS-PA

PROFIBUS-PA (*Process Automation*) là một thể loại bus trường thích hợp cho các hệ thống điều khiển trong các ngành công nghiệp chế biến, đặc biệt là trong hóa chất và hóa dầu. Thực chất, PROFIBUS-PA là một sự mở rộng của PROFIBUS-DP với kỹ thuật truyền dẫn MBP theo IEC 1158-2 cũ và một số qui định chuyên biệt (*profile*) về thông số và đặc tính của cho các thiết bị trường. Các qui định chuyên biệt này tạo điều kiện cho khả năng tương tác và thay thế lẫn nhau giữa các thiết bị của nhiều nhà sản xuất khác nhau. Việc mô tả các chức năng và đặc tính hoạt động của các thiết bị dựa mô hình khối chức năng quen thuộc. Xét về mặt kỹ thuật, PROFIBUS-PA không những hoàn toàn có thể thay thế các phương pháp truyền tín hiệu với 4-20 mA hoặc HART, mà còn đem lại nhiều ưu thế của một hệ thống bus trường.

Với khả năng đồng tải nguồn, PROFIBUS-PA cho phép nối mạng các thiết bị đo lường và điều khiển tự động trong các ứng dụng công nghiệp chế biến bằng một cáp đôi dây xoắn duy nhất, sử dụng tốc độ truyền cố định là 31.25 kbit/s. PROFIBUS-PA cũng cho phép thực hiện bảo trì, bảo dưỡng cũng như thay thế các trạm thiết bị trong khi vận hành. Đặc biệt, PRFIBUS-PA được phát triển để thích hợp sử dụng trong các khu vực nguy

<!-- PAGE pdf=173 book=158 -->
hại, dễ cháy nổ thuộc kiểu bảo vệ "an toàn riêng"<sup>7</sup> (EEx ia/ib) hoặc "đóng kín"<sup>8</sup> (EEx d).

#### Kiến trúc giao thức

Xét theo mô hình qui chiếu OSI, PROFIBUS-PA giống hoàn toàn PROFIBUS-DP từ lớp liên kết dữ liệu (FDL) trở lên. Vì vậy việc ghép nối giữa hai hệ thống có thể thực hiện đơn giản qua các bộ chuyển đổi (*DP/PA-Link* hoặc *DP/PA-Coupler*), như được minh họa trên *Hình 4.9*. Mỗi thiết bị trường PA cũng được coi như một DP-Slave. Các giá trị đo, giá trị điều khiển và trạng thái của các thiết bị trường PA trao đổi tuần hoàn với DP-Master (DPM1) qua các chức năng DP cơ sở (DP-V0). Mặt khác, các dữ liệu không tuần hoàn như tham số thiết bị, chế độ vận hành, thông tin bảo dưỡng và chẩn đoán được trao đổi với các công cụ phát triển (DPM2) qua các chức năng DP mở rộng (DP-V1). Bên cạnh các chức năng DP chuẩn, PA còn bổ sung một hàm quản trị hệ thống có đồng bộ hóa thời gian.

> **[HÌNH VẼ - Hình 4.9: Cấu hình ghép nối PROFIBUS-DP/PA]**
> - **Loại hình:** Sơ đồ cấu trúc mạng
> - **Các thành phần & nhãn chữ trong hình:**
>   - Đường bus chính nằm ngang có nhãn `PROFIBUS-DP`.
>   - Phía trên bus: `PLC (DP-Master)` (hình ảnh rack PLC, bên trái) và `PC (DP-Master)` (hình ảnh máy tính, bên phải).
>   - Phía dưới bus (từ trái sang phải): một thiết bị trường (hình ảnh van/động cơ, không có nhãn) nối trực tiếp vào PROFIBUS-DP; `I/O phân tán (DP-Slave)`; `DP/PA-Link (DP-Slave)`.
>   - Từ `DP/PA-Link` có mũi tên đi sang phải nối tới đường bus thứ hai có nhãn `PROFIBUS-PA`, nằm trong vùng hình răng cưa/vụ nổ (khu vực nguy hiểm dễ cháy nổ) có biểu tượng `Ex` hình lục giác; trên PROFIBUS-PA nối hai thiết bị trường (hình ảnh cảm biến/thiết bị đo).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Hai trạm chủ (PLC và PC) cùng nằm trên PROFIBUS-DP; các trạm tớ gồm I/O phân tán, thiết bị trường và bộ chuyển đổi DP/PA-Link. DP/PA-Link là một DP-Slave trên phía DP, đồng thời ghép nối sang đoạn PROFIBUS-PA trong khu vực nguy hiểm (Ex), nơi các thiết bị trường PA được nối vào.

#### Giao diện bus an toàn riêng (EEx ia/ib)

Các yêu cầu cụ thể đặt ra cho một giao diện bus PROFIBUS-PA an toàn riêng bao gồm:

- Một đoạn mạng chỉ được phép có một nguồn nuôi tích cực.

---

<sup>7</sup> "intrinsically safe"

<sup>8</sup> "encapsulation"

<!-- PAGE pdf=174 book=159 -->
- Mỗi trạm tiêu thụ một dòng cơ sở cố định (≥ 10mA) ở trạng thái xác lập.
- Mỗi trạm được coi như một tải tiêu thụ dòng thụ động, điện cảm và điện dung nội bỏ qua được.
- Mỗi trạm khi phát tín hiệu đi không được phép nạp thêm nguồn vào đường bus.

#### PA-Profile

*PA-Profile* hỗ trợ khả năng tương tác và thay thế lẫn nhau giữa các thiết bị của nhiều nhà sản xuất khác nhau. Các thiết bị trường PA được chia thành hai loại, dựa theo các profile như sau:

- *Profile cấp A*: Qui định đặc tính và chức năng cho các thiết bị đơn giản như các cảm biến nhiệt độ, áp suất, đo mức hoặc lưu lượng và các cơ cấu truyền động. Các giá trị cũng như tham số có thể truy nhập là giá trị và trạng thái biến quá trình, đơn vị đo, phạm vi làm việc, giới hạn trễ (*hysteresis*) và ngưỡng cảnh báo.
- *Profile cấp B*: Qui định đặc tính và chức năng cho các thiết bị có chức năng phức hợp, hay còn gọi là các thiết bị trường thông minh. Bên cạnh các chức năng của cấp A, các chức năng này bao hàm khả năng gán địa chỉ tự động, đồng bộ hóa thời gian, cơ sở dữ liệu phân tán, tự mô tả thiết bị qua ngôn ngữ DDL (*Device Description Language*) và lập lịch khối chức năng.

#### Các khối PA

PA-Profile sử dụng mô hình khối để mô tả các chức năng và tham số thiết bị. Mỗi khối đại diện cho một chức năng sử dụng, ví dụ vào hoặc ra tương tự. Các khối chức năng có thể được liên kết logic với nhau qua các đầu vào và đầu ra, tạo ra một chương trình ứng dụng. Trên thực tế, một mối liên kết logic giữa hai khối chức năng thuộc hai trạm thiết bị sẽ được thực hiện bằng một mối liên kết truyền thông của hệ thống bus.

Ba loại khối đặc thù cho các thiết bị PA là:

- Khối vật lý (*physical block*) chứa các thông tin chung của một thiết bị như tên thiết bị, nhà sản xuất, chủng loại, mã số serie.
- Khối biến đổi (*transducer block*) chứa các tham số cần thiết cho việc ghép nối một thiết bị trường với quá trình kỹ thuật, ví dụ các thông tin phục vụ chỉnh định (*calibration*) và chẩn đoán vào/ra.

<!-- PAGE pdf=175 book=160 -->
- Khối chức năng có trách nhiệm thực hiện chức năng vào/ra (AI, AO, DI, DO) nằm trong một sách lược điều khiển.

Các khối được các nhà sản xuất thực hiện và tích hợp trong các thiết bị trường. Các công cụ phát triển có thể truy nhập các khối, đặt tham số và liên kết chúng với nhau tạo nên các chương trình ứng dụng.

### 4.1.9 Ghi chú và tài liệu tham khảo

PROFIBUS là một trong tám hệ thống bus trường được IEC chuẩn hóa quốc tế vào cuối năm 1999 trong IEC 61158. Bên cạnh các tài liệu nguyên bản như chuẩn Đức DIN 19245, chuẩn châu Âu EN 50170 và cuối cùng là chuẩn quốc tế IEC 61158 thì một số tài liệu trên trang Web của *PROFIBUS International* cũng cung cấp các thông tin tương đối chi tiết về các đặc tính kỹ thuật của hệ thống bus này. Tuy nhiên, sự phát triển liên tục của PROFIBUS trong những năm gần đây, một số tài liệu cũ đã trở nên lạc hậu. Ví dụ, một tài liệu tổng quan về kỹ thuật hay được trích dẫn trước kia là [5] hiện nay đã không còn mang tính thời sự và đã được thay bằng [6].

Bên cạnh các tài liệu chuẩn trên, người đọc có thể tham khảo [7], một tài liệu mang tính ứng dụng, giới thiệu một số chi tiết về phát triển, vận hành và bảo trì các hệ sử dụng PROFIBUS-PA.

#### Tài liệu tham khảo

- [1] Chuẩn DIN 19245: *PROFIBUS-Norm*. Beuth-Verlag, Berlin,1995.
- [2] Chuẩn EN 50170 (Vol. 2): *PROFIBUS Specification, Normative Parts*. PROFIBUS International, 1998.
- [3] Chuẩn IEC 61158 (Part 2-6): *Digital data communications for measurement and control - Fieldbus for use in industrial control systems*.
- [4] K. Bender: *PROFIBUS - Der Feldbus für die Automation*. 2. Auflage, Hanser-Verlag, München 1992.
- [5] PROFIBUS International: *PROFIBUS Technical Overview*. PROFIBUS International, 1999. www.profibus.com.
- [6] PROFIBUS International: *PROFIBUS Technology and Application*. PROFIBUS International, 2003. www.profibus.com.
- [7] Jonas Berge: Fieldbuses for Process Control: Engineering, Operation and Maintenance. ISA, 2002.

<!-- PAGE pdf=176 book=161 -->
## 4.2 CAN

CAN (*Controller Area Network*) xuất phát là một phát triển chung của hai hãng Bosch và Intel phục vụ việc nối mạng trong các phương tiện giao thông cơ giới để thay thế cách nối điểm-điểm cổ điển, sau được chuẩn hóa quốc tế trong ISO 11898. Trong một số chủng loại ô tô cỡ lớn, chiều dài dây dẫn tổng cộng trong cách nối điểm-điểm có thể lên tới vài kilômét, tính riêng khối lượng dây dẫn lên tới hàng trăm kilôgam. Chỉ cần quan tâm tới các yếu tố này cũng có thể thấy hiệu quả của việc sử dụng một hệ thống bus trường như CAN. Nhờ tốc độ truyền dẫn tương đối cao ở khoảng cách ngắn cũng như ưu thế ở một số đặc tính kỹ thuật khác mà công nghệ này cũng đã thâm nhập được vào một số lĩnh vực tự động hóa quá trình công nghiệp.

### 4.2.1 Kiến trúc giao thức

Đối chiếu với mô hình ISO/OSI, CAN định nghĩa lớp liên kết dữ liệu gồm hai lớp con (LLC và MAC) cũng như phần chính của lớp vật lý (*Hình 4.10*).

- Lớp vật lý đề cập tới việc truyền tín hiệu, vì thế định nghĩa cụ thể phương thức định thời, tạo nhịp bit (*bit timing*), phương pháp mã hóa bit và đồng bộ hóa. Tuy nhiên, chuẩn CAN không qui định các đặc tính của các bộ thu phát, với mục đích cho phép lựa chọn môi trường truyền cũng như mức tín hiệu thích hợp cho từng lĩnh vực ứng dụng.
- Lớp điều khiển truy nhập môi trường (MAC) là phần cốt lõi trong kiến trúc giao thức CAN. Lớp MAC có trách nhiệm tạo khung thông báo, điều khiển truy nhập môi trường, xác nhận thông báo và kiểm soát lỗi.
- Lớp điều khiển liên kết logic (LLC) đề cập tới các dịch vụ gửi dữ liệu và yêu cầu dữ liệu từ xa, thanh lọc thông báo, báo cáo tình trạng quá tải và hồi phục trạng thái.

Trong phiên bản CAN2.0B, đặc tả CAN chỉ định nghĩa lớp MAC và một phần lớp LLC. Trong các phiên bản trước đó, hai lớp con của lớp liên kết dữ liệu được gọi là lớp đối tượng (*Object Layer*) và lớp truyền (*Transfer

<!-- PAGE pdf=177 book=162 -->
*Layer*)<sup>9</sup>. Trong các hệ thống bus tiêu biểu xây dựng trên cơ sở CAN như CANOpen (CAn in Automation), DeviceNet (Allen-Bradley) và SDS (Honeywell), giao thức và các dịch vụ của lớp ứng dụng được định nghĩa cụ thể. Cũng như nhiều chuẩn bus trường khác, các lớp từ 3 đến 6 không thể hiện ở CAN.

> **[HÌNH VẼ - Hình 4.10: Phạm vi định nghĩa của CAN trong mô hình OSI]**
> - **Loại hình:** Mô hình lớp OSI (ngăn xếp giao thức)
> - **Các thành phần & nhãn chữ trong hình (từ trên xuống dưới):**
>   - `CAL, DeviceNet, SDS` → ngoặc bên phải: `Lớp ứng dụng`.
>   - `Lớp 3-6 (Không thể hiện)`.
>   - `LLC - Điều khiển liên kết logic` và (ngăn cách bằng đường nét đứt) `MAC - Điều khiển truy nhập môi trường` → ngoặc bên phải chung: `Lớp liên kết dữ liệu`.
>   - `Mã hóa bit, Tạo nhịp/đồng bộ nhịp` và (ngăn cách bằng đường nét đứt) `(Bộ thu phát)` → ngoặc bên phải chung: `Lớp vật lý`.
>   - Dưới cùng: đường nằm ngang `Môi trường truyền dẫn` nối vào ngăn xếp.
>   - Ngoặc bên trái có nhãn `CAN` bao trùm từ `LLC` xuống tới `Mã hóa bit, Tạo nhịp/đồng bộ nhịp` (không bao gồm `(Bộ thu phát)`).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** CAN chỉ định nghĩa hai lớp con LLC và MAC của lớp liên kết dữ liệu cùng phần trên của lớp vật lý (mã hóa bit, tạo nhịp/đồng bộ nhịp); bộ thu phát không thuộc phạm vi chuẩn CAN; lớp 3-6 không thể hiện; lớp ứng dụng do các hệ thống như CAL, DeviceNet, SDS định nghĩa.

Hầu hết các hệ thống mạng công nghiệp dựa trên cơ sở của CAN thực hiện lớp vật lý theo chuẩn ISO 11898.

### 4.2.2 Cấu trúc mạng và kỹ thuật truyền dẫn

CAN thực chất chỉ là chuẩn giao thức từ phần trên của lớp vật lý cho tới hết lớp liên kết dữ liệu, vì vậy không qui định cụ thể về, chuẩn truyền dẫn cũng như môi trường truyền thông. Thực tế, cáp đôi dây xoắn kết hợp với chuẩn RS-485 cũng như cáp quang được sử dụng rộng rãi. Đối với cáp đôi dây xoắn, cấu trúc mạng thích hợp nhất là cấu trúc đường thẳng, mắc theo kiểu đường trục/đường nhánh (*trunkline/dropline*), trong đó chiều dài đường nhánh hạn chế dưới 0.3m. Tốc độ truyền có thể lựa chọn ở nhiều

---

<sup>9</sup> Tuy nhiên vì lý do tương thích, phiên bản 1.2 vẫn được giữ lại trong Part A (CAN2.0A)

<!-- PAGE pdf=178 book=163 -->
mức khác nhau, tuy nhiên phải thống nhất và cố định trong toàn bộ mạng. Do có sự ràng buộc giữa tốc độ truyền và chiều dài dây dẫn trong phương pháp truy nhập bus CSMA/CA, tốc độ truyền tối đa là 1Mbit/s ở khoảng cách 40m và 50kbit/s ở khoảng cách 1000m. Số trạm phụ thuộc nhiều vào cấu trúc mạng, cáp truyền và đặc tính điện học của các bộ thu phát, thông thường hạn chế ở con số 64 đối với cấu trúc đường thẳng sử dụng đôi dây xoắn.

CAN phân biệt hai trạng thái logic của tín hiệu là mức trội (*dominant*) và mức lặn (*recessive*), tuy nhiên không qui định rõ giá trị bit nào ứng với mức tín hiệu nào. Trong trường hợp cả bit trội và bit lặn được phát đồng thời thì bit trội sẽ lấn át và tín hiệu trên bus sẽ có mức trội. Trong thực tế, nếu sử dụng mạch AND thì mức trội phải tương ứng với bit 0 và mức lặn tương ứng với bit 1. Trạng thái vật lý (VD điện áp, ánh sáng) thể hiện mức logic không được định nghĩa trong chuẩn.

### 4.2.3 Cơ chế giao tiếp

Đặc trưng của CAN là phương pháp định địa chỉ và giao tiếp hướng đối tượng, trong khi hầu hết các hệ thống bus trường khác đều giao tiếp dựa vào địa chỉ các trạm. Mỗi thông tin trao đổi trong mạng được coi như một đối tượng, được gán một mã số căn cước. Thông tin được gửi trên bus theo kiểu truyền thông báo với độ dài có thể khác nhau.

Các thông báo không được gửi tới một địa chỉ nhất định mà bất cứ trạm nào cũng có thể nhận theo nhu cầu. Nội dung mỗi thông báo được các trạm phân biệt qua một mã căn cước (IDENTIFIER). Mã căn cước không nói lên địa chỉ đích của thông báo, mà chỉ biểu diễn ý nghĩa của dữ liệu trong thông báo. Vì thế, mỗi trạm trên mạng có thể tự quyết định tiếp nhận và xử lý thông báo hay không tiếp nhận thông báo qua phương thức lọc thông báo (*Message Filtering*). Cũng nhờ sử dụng phương thức lọc thông báo, nhiều trạm có thể đồng thời nhận cùng một thông báo và có các phản ứng khác nhau.

Một trạm có thể yêu cầu một trạm khác gửi dữ liệu bằng cách gửi một khung REMOTE FRAME. Trạm có khả năng cung cấp nội dung thông tin đó sẽ gửi trả lại một khung dữ liệu DATA FRAME có cùng mã căn cước với khung yêu cầu.

Bên cạnh tính năng đơn giản, cơ chế giao tiếp hướng đối tượng ở CAN còn mang lại tính linh hoạt và tính nhất quán dữ liệu của hệ thống. Một

<!-- PAGE pdf=179 book=164 -->
trạm CAN không cần biết thông tin cấu hình hệ thống (ví dụ địa chỉ trạm), nên việc bổ sung hay bỏ đi một trạm trong mạng không đòi hỏi bất cứ một sự thay đổi nào về phần cứng hay phần mềm ở các trạm khác. Trong một mạng CAN, có thể chắc chắn rằng một thông báo hoặc được tất cả các trạm quan tâm tiếp nhận đồng thời, hoặc không được trạm nào tiếp nhận. Tính nhất quán dữ liệu được đảm bảo qua các phương pháp gửi đồng loạt và xử lý lỗi.

### 4.2.4 Cấu trúc bức điện

Hầu hết các hệ thống bus đều sử dụng phương pháp định địa chỉ theo trạm. Để có thể thực hiện giao tiếp, mỗi thành viên tham gia mạng nhận được một địa chỉ riêng biệt, đặt trực tiếp qua phần cứng hoặc bằng công cụ phần mềm. Khác biệt với phương pháp thông dụng này, CAN sử dụng phương thức định địa chỉ theo đối tượng. Các đối tượng được hiểu ở đây chính là đại diện cho các thông báo mang dữ liệu quan tâm như giá trị đo, giá trị điều khiển và thông tin trạng thái.

Mỗi đối tượng thông báo có một tên riêng biệt, hay nói cách khác là một căn cước (IDENTIFIER), được sử dụng để truy cập trên bus. Mỗi bức điện sẽ có một ô chứa căn cước của đối tượng với chiều dài 11 bit (dạng khung chuẩn theo CAN2.0A, *Standard Frames*) hoặc 29 bit (dạng khung mở rộng theo CAN2.0B, *Extended Frames*).

CAN định nghĩa 4 kiểu bức điện sau:

- Khung dữ liệu (DATA FRAME) mang dữ liệu từ một trạm truyền tới các trạm nhận.
- Khung yêu cầu dữ liệu (REMOTE FRAME) được gửi từ một trạm yêu cầu truyền khung dữ liệu với cùng mã căn cước.
- Khung lỗi (ERROR FRAME) được gửi từ bất kỳ trạm nào phát hiện lỗi bus.
- Khung quá tải (OVERLOAD FRAME) được sử dụng nhằm tạo một khoảng cách thời gian bổ sung giữa hai khung dữ liệu hoặc yêu cầu dữ liệu trong trường hợp một trạm bị quá tải.

Các khung dữ liệu và yêu cầu dữ liệu có thể sử dụng ở cả dạng khung chuẩn và dạng khung mở rộng. Giữa hai khung dữ liệu hoặc yêu cầu dữ liệu cần một khoảng cách ít nhất là 3 bit lặn để phân biệt, được gọi là

<!-- PAGE pdf=180 book=165 -->
INTERFRAME SPACE. Trong trường hợp quá tải, khoảng cách này sẽ lớn hơn bình thường.

#### Khung dữ liệu / yêu cầu dữ liệu

Mỗi khung dữ liệu có thể mang từ 0 tới 8 Byte dữ liệu sử dụng. Chuẩn CAN không qui định giao thức và các dịch vụ trên lớp 2, do đó việc diễn giải vùng dữ liệu này như thế nào thuộc toàn quyền người sử dụng. Các bức điện nhỏ có thể không thích hợp với một số lĩnh vực ứng dụng nhất định, nhưng tạo lợi thế về tính năng thời gian thực. Cụ thể, tình trạng một thành viên chiếm giữ bus trong một thời gian dài nhờ vậy sẽ không xảy ra.

> **[HÌNH VẼ - Hình 4.11: Cấu trúc khung dữ liệu ở CAN]**
> - **Loại hình:** Khung bức điện
> - **Các thành phần & nhãn chữ trong hình:** Hàng `Số bit` cho các ô từ trái sang phải:
>   1. `1` bit – `Khởi đầu khung (Start of Frame)`
>   2. `12 hoặc 32` bit – `Phân xử (Arbitration Field)`
>   3. `6` bit – `Điều khiển (Control Field)`
>   4. `0...64` bit – `Dữ liệu (Data Field)`
>   5. `15` bit + `1` bit (ngăn cách bằng nét chấm) – `Kiểm soát lỗi CRC (15 bit CRC sequence, 1 bit CRC delimiter)`
>   6. `1` bit + `1` bit (ngăn cách bằng nét chấm) – `Xác nhận ACK (1 bit ACK slot, 1 bit ACK delimiter)`
>   7. `7` bit – `Kết thúc khung (End of Frame)`
>   8. Ô nét đứt sau khung, có mũi tên hai chiều phía trên – `Khoảng cách giữa 2 khung hoặc khung quá tải (Interframe Space / Overload Frame)`; tiếp theo là phần đầu của khung kế tiếp.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Thứ tự truyền từ trái sang phải: SOF (1) → Arbitration (12 hoặc 32) → Control (6) → Data (0...64) → CRC (15 + 1 delimiter) → ACK (1 slot + 1 delimiter) → EOF (7) → Interframe Space/Overload Frame. Ô phân xử 12 bit cho khung chuẩn, 32 bit cho khung mở rộng; dữ liệu tối đa 64 bit (8 byte).

Cấu trúc khung dữ liệu ở CAN được mô tả trên *Hình 4.11*. Khung yêu cầu dữ liệu cũng có cấu trúc tương tự như khung dữ liệu, nhưng không mang dữ liệu và khác với khung dữ liệu ở bit cuối của ô phân xử.

- Khởi đầu khung là một bit trội và đánh dấu khởi đầu của một khung dữ liệu hoặc khung yêu cầu dữ liệu. Tất cả các trạm sẽ phải đồng bộ hóa dựa vào bit khởi đầu này.
- Ô phân xử được sử dụng là mức ưu tiên của bức điện, quyết định quyền truy nhập bus khi có nhiều thông báo được gửi đi đồng thời. Ô phân xử có chiều dài 12 bit đối với dạng khung chuẩn và 32 bit đối với dạng khung mở rộng, trong đó mã căn cước dài 11 hoặc 29 bit. Bit cuối cùng của ô phân xử được gọi là bit RTR (*Remote

<!-- PAGE pdf=181 book=166 -->
*Transmission Request*), dùng để phân biệt giữa khung dữ liệu (bit trội) và khung yêu cầu dữ liệu (bit lặn).
- Ô điều khiển dài 6 bit, trong đó 4 bit cuối mã hóa chiều dài dữ liệu (bit trội = 0, bit lặn = 1). Tùy theo dạng khung là chuẩn hay mở rộng mà ý nghĩa của hai bit còn lại khác nhau một chút.
- Ô dữ liệu có chiều dài từ 0..8 byte, trong đó mỗi byte được truyền đi theo thứ tự từ bit có giá trị cao nhất (MSB) đến bit có giá trị thấp nhất (LSB).
- Ô kiểm soát lỗi CRC bao gồm 15 bit được tính theo phương pháp CRC và 1 bit lặn phân cách. Dãy bit đầu vào để tính bao gồm bit khởi đầu khung, ô phân xử, ô điều khiển và ô dữ liệu, với đa thức phát
  $G = X^{15} + X^{14} + X^{10} + X^{8} + X^{7} + X^{4} + X^{3} + 1$
- Ô xác nhận ACK (*Acknowlegment*) gồm 2 bit, được phát đi là các bit lặn. Mỗi trạm nhận được bức điện phải kiểm tra mã CRC, nếu đúng sẽ phát chồng một bit trội trong thời gian nhận được bit ARC đầu tiên (*ARC slot*). Như vậy, một bức điện được truyền chính xác sẽ có một bit ARC trội nằm giữa hai bit lặn phân cách (một bit phân cách CRC và một bit phân cách ACK).
- Kết thúc khung được đánh dấu bằng 7 bit lặn.

#### Khung lỗi

Một khung lỗi được gửi từ bất kỳ trạm nào phát hiện lỗi trên bus. Khung lỗi bao gồm cờ lỗi (*Error Flag*) và phân cách lỗi (*Error Delimiter*). CAN phân biệt hai loại lỗi là lỗi chủ động (*Active Error*) và lỗi bị động (*Passive Error*). Tương ứng với chúng là hai dạng cờ lỗi:

- Dạng cờ lỗi chủ động bao gồm sáu bit trội liền nhau.
- Dạng cờ lỗi bị động bao gồm sáu bit lặn liền nhau, trừ trường hợp nó bị ghi đè lên bởi các bit trội từ các trạm khác.

Một trạm "lỗi chủ động" khi phát hiện lỗi sẽ báo hiệu bằng cách gửi một cờ lỗi chủ động. Cờ lỗi chủ động vi phạm luật nhồi bit (xem phần mã hóa bit) hoặc phá bỏ dạng cố định của ô ACK hay ô kết thúc khung. Chính vì vậy, tất cả các trạm khác cũng phát hiện ra lỗi và bắt đầu gửi cờ lỗi. Cuối cùng, dãy bit trội quan sát được trên bus thực tế là kết quả của sự xếp chồng nhiều cờ lỗi khác nhau phát riêng từ các trạm. Tổng chiều dài của dãy này xê dịch trong khoảng từ 6 tới 12 bit.

<!-- PAGE pdf=182 book=167 -->
> **[HÌNH VẼ - Hình 4.12: Cấu trúc khung lỗi ở CAN]**
> - **Loại hình:** Khung bức điện kèm giản đồ tín hiệu mức logic trên bus
> - **Các thành phần & nhãn chữ trong hình:**
>   - Hàng `Số bit`, các ô từ trái sang phải: `6` | `0...6` | `8` | ô nét đứt (khoảng trống) | phần đầu khung kế tiếp.
>   - Ô `6` có mũi tên phía trên đánh dấu `Cờ lỗi (Error Flag)`.
>   - Hai ô `6` và `0...6` có mũi tên phía dưới đánh dấu `Xếp chồng cờ lỗi`.
>   - Ô `8`: `Phân cách lỗi Error delimiter`.
>   - Ô nét đứt sau ô `8` có mũi tên phía trên: `Khoảng trống giữa 2 khung hoặc khung quá tải (Interframe Space / Overload Frame)`.
>   - Phía dưới: giản đồ tín hiệu với hai mức `mức lặn` (trên) và `mức trội` (dưới); chú thích `Trạng thái logic của tín hiệu trên bus (trường hợp lỗi chủ động)`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Tín hiệu bus ban đầu ở mức lặn, chuyển xuống mức trội suốt khoảng cờ lỗi 6 bit cộng phần xếp chồng 0...6 bit (tổng 6 đến 12 bit trội), sau đó trở lại mức lặn trong suốt 8 bit phân cách lỗi và tiếp tục ở mức lặn trong khoảng trống giữa 2 khung.

Phân cách lỗi được đánh dấu bằng 8 bit lặn liên tục. Sau khi gửi xong một cờ lỗi, mỗi trạm phải gửi tiếp một số bit lặn và đồng thời quan sát bus. Cho đến khi phát hiện ra một bit lặn (tức là khi các trạm khác đã gửi xong cờ lỗi chủ động), chúng sẽ phát tiếp 7 bit lặn.

#### Khung quá tải

Một khung quá tải có cấu trúc tương tự như khung lỗi (*Hình 4.12*), bao gồm cờ quá tải (*Overload Flag*) và phân cách quá tải (*Overload Delimiter*).

Cờ quá tải bao gồm sáu bit trội, tương tự như cờ lỗi chủ động. Cờ quá tải phá bỏ dạng cố định của ô INTERMISSION ở khoảng trống giữa hai khung. Chính vì vậy, tất cả các trạm khác cũng phát hiện tình trạng quá tải và bắt đầu gửi cờ quá tải. Cuối cùng, dãy bit trội quan sát được trên bus thực tế là kết quả của sự xếp chồng nhiều cờ lỗi khác nhau phát riêng từ các trạm.

Cũng giống như khung lỗi, phân cách quá tải được đánh dấu bằng tám bit lặn liên tục. Sau khi gửi xong một cờ , mỗi trạm phải quan sát bus cho đến khi phát hiện ra một bit lặn. Tại thời điểm đó tất cả các trạm khác đã gửi xong cờ quá tải, chúng sẽ phát tiếp 7 bit lặn. Tối đa là hai khung quá tải có thể sử dụng nhằm tạo thời gian trễ giữa hai khung dữ liệu hoặc yêu cầu dữ liệu.

<!-- PAGE pdf=183 book=168 -->
> **[HÌNH VẼ - Hình 4.13: Cấu trúc khung quá tải ở CAN]**
> - **Loại hình:** Khung bức điện kèm giản đồ trạng thái logic tín hiệu trên bus.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Hàng "Số bit" gồm các trường (từ trái sang phải): `6` | `0...6` | `8` | (khoảng trống nét đứt) | khung tiếp theo.
>   - "Cờ quá tải (Overload Flag)": chỉ trường 6 bit đầu tiên.
>   - "Xếp chồng cờ quá tải": chỉ khoảng gồm trường 6 bit và trường 0...6 bit.
>   - "Phân cách quá tải (Overload delimiter)": trường 8 bit.
>   - "Khoảng trống giữa 2 khung hoặc khung quá tải (Interframe Space/Overload Frame)": phần nét đứt sau trường phân cách quá tải, trước khung tiếp theo.
>   - Giản đồ "Trạng thái logic của tín hiệu trên bus" với hai mức: "mức lặn" (trên) và "mức trội" (dưới).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Khung quá tải bắt đầu bằng cờ quá tải 6 bit, có thể bị xếp chồng thêm 0...6 bit (cờ quá tải của các trạm khác), tín hiệu ở mức trội trong suốt phần cờ quá tải và xếp chồng cờ quá tải; sau đó là phần phân cách quá tải 8 bit ở mức lặn; tiếp theo là khoảng trống giữa 2 khung hoặc một khung quá tải khác.

### 4.2.5 Truy nhập bus

CAN sử dụng phương pháp truy nhập môi trường CSMA/CA, tức điều khiển phân kênh theo từng bit. Phương pháp phân mức ưu tiên truy nhập bus dựa theo tính cấp thiết của nội dung thông báo. Mức ưu tiên này phải được đặt cố định, trước khi hệ thống đi vào vận hành. Thực tế, mã căn cước không những mang ý nghĩa của dữ liệu trong thông báo, mà còn đồng thời được sử dụng là mức ưu tiên.

Bất cứ một trạm nào trong mạng cũng có thể bắt đầu gửi thông báo, mỗi khi đường truyền rỗi. Mỗi bức điện đều bắt đầu bằng một bit khởi điểm và mã căn cước, vì thế nếu hai hoặc nhiều trạm cùng đồng thời bắt đầu gửi thông báo, việc xung đột trên đường truyền sẽ được phân xử dựa theo từng bit của mã căn cước. Mỗi bộ thu phát đều phải so sánh mức tín hiệu của mỗi bit gửi đi với mức tín hiệu quan sát được trên bus. Nếu hai mức tín hiệu có trạng thái logic giống nhau thì trạm có quyền phát bit tiếp theo, trường hợp ngược lại sẽ phải dừng ngay lập tức.

Trong trường hợp thực hiện bit giá trị 0 ứng với mức trội và bit giá trị 1 ứng với mức lặn, bit 0 sẽ lấn át. Vì vậy, một thông báo có mã căn cước nhỏ nhất sẽ được tiếp tục phát. Hay nói một cách khác, thông báo nào có mã căn cước càng bé thì mức ưu tiên càng cao. Trong trường hợp xảy ra va chạm giữa một thông báo mang dữ liệu (DATA FRAME) và một thông báo yêu cầu gửi dữ liệu (REMOTE FRAME) với cùng mã căn cước, thông báo mang dữ liệu sẽ được ưu tiên. Phương thức phân xử này không những đảm

<!-- PAGE pdf=184 book=169 -->
bảo thông tin không bị mất mát, mà còn nâng cao hiệu quả sử dụng đường truyền.

### 4.2.6 Bảo toàn dữ liệu

Nhằm đảm bảo mức an toàn tối đa trong truyền dẫn dữ liệu, mỗi trạm CAN đều sử dụng kết hợp nhiều biện pháp để tự kiểm tra, phát hiện và báo hiệu lỗi. Các biện pháp kiểm soát lỗi sau đây được áp dụng:

- Theo dõi mức tín hiệu của mỗi bit truyền đi và so sánh với với tín hiệu nhận được trên bus
- Kiểm soát qua mã CRC
- Thực hiện nhồi bit (nhồi một bit nghịch đảo sau năm bit giống nhau)
- Kiểm soát khung thông báo.

Với các biện pháp trên, hiệu quả đạt được là:

- Phát hiện được tất cả các lỗi toàn cục
- Phát hiện được tất cả các lỗi cục bộ tại bộ phát
- Phát hiện được tới 5 bit lỗi phân bố ngẫu nhiên trong một bức điện
- Phát hiện được các lỗi đột ngột có chiều dài nhỏ hơn 15 bit trong một thông báo
- Phát hiện được các lỗi có số bit lỗi là chẵn
- Tỉ lệ lỗi còn lại (xác suất một thông báo còn bị lỗi không phát hiện) nhỏ hơn $4.7 \cdot 10^{-11}$.

Tất cả các trạm nhận thông báo phải kiểm tra sự nguyên vẹn của thông tin và xác nhận thông báo. Khi phát hiện ra sự sai lệch trong một thông báo, các trạm đều có trách nhiệm truyền khung lỗi. Các thông báo bị lỗi đó sẽ bị dừng và được tự động phát lại. Thời gian hồi phục từ khi phát hiện lỗi đến khi bắt đầu gửi thông báo tiếp theo tối đa là 31 thời gian bit, nếu như không có lỗi xảy ra tiếp theo.

Các trạm CAN có khả năng phân biệt giữa nhiễu nhất thời với lỗi kéo dài, ví dụ lỗi khi một trạm có sự cố. Các trạm bị hỏng sẽ được tự động tách ra khỏi mạng (về mặt logic).

<!-- PAGE pdf=185 book=170 -->
### 4.2.7 Mã hóa bit

Trước khi được chuyển đổi thành tín hiệu trên đường truyền, CAN sử dụng phương pháp nhồi bit (*bit stuffing*). Dãy bit đầu vào cần nhồi bao gồm bit khởi đầu khung, ô phân xử, ô điều khiển, dữ liệu và dãy CRC. Khi năm bit liên tục giống nhau, bộ phát sẽ tự động bổ sung một bit nghịch đảo vào cuối. Bên nhận sẽ phát hiện ra bit được nhồi và tái tạo thông tin ban đầu. Việc nhồi bit không được thực hiện với các phần còn lại của khung dữ liệu và khung yêu cầu dữ liệu, cũng như với các khung lỗi và khung quá tải. Cuối cùng, dãy bit được mã hóa theo phương pháp *Non-Return-to-Zero* (NRZ), có nghĩa là trong suốt một chu kỳ bit, mức tín hiệu hoặc là trội hoặc là lặn.

### 4.2.8 Các hệ thống tiêu biểu dựa trên CAN

Như đã đề cập, CAN không qui định các giao thức và dịch vụ thuộc lớp ứng dụng, mà để các hệ thống bus thực hiện theo yêu cầu cụ thể khác nhau. Có thể nêu ra ba ví dụ thực hiện tiêu biểu là CANOpen, DeviceNet và SDS. Phần dưới đây sơ lược các đặc điểm của CANopen và SDS. Do ứng dụng công nghiệp rộng rãi, DeviceNet sẽ được giới thiệu riêng trong mục 3.3.

#### CANopen

CANopen là một hệ thống mạng do tổ chức *CAN in Automation* phát triển dựa trên CAN, sử dụng lớp vật lý theo chuẩn ISO 11898 (gần đồng nhất với RS-485). Hơn nữa, lớp ứng dụng của CANopen lại được định nghĩa trên cơ sở của CAL (*CAN Application Layer*). Có thể nói CANopen là "CAN-Bus của châu Âu". Các lĩnh vực ứng dụng tiêu biểu là các hệ thống điều khiển chuyển động, các dây chuyền lắp ráp và xử lý nguyên liệu. Ví dụ, các thiết bị được nối mạng có thể là các khối cảm biến đa kênh, cảm biến thông minh, van khí nén, bộ đọc mã vạch, cơ cấu truyền động và giao diện vận hành.

Có thể nêu ra một vài ưu điểm tiêu biểu của CANopen là:

- Độ tin cậy cao nhờ các biện pháp bảo toàn dữ liệu tốt
- Hiệu suất sử dụng đường truyền lớn
- Thích hợp với điều khiển chuyển động tốc độ cao và điều khiển mạch vòng kín hơn so với các hệ thống mạng khác dựa trên CAN.

<!-- PAGE pdf=186 book=171 -->
Giống như các hệ thống mạng khác dựa trên CAN, nhược điểm của CANopen là sự ràng buộc về tốc độ truyền và chiều dài mạng, cũng như lượng dữ liệu hạn chế ở 8 byte trong mỗi bức điện. Bên cạnh đó, giao thức của CANopen cũng tương đối phức tạp, phạm vi chấp nhận hạn chế ở châu Âu.

Phát huy các thế mạnh của CAN, CANopen phát triển một họ các qui chuẩn giao thức cao cấp (lớp ứng dụng và profile giao tiếp) cung cấp các chức năng bổ sung như các đối tượng giao tiếp chuẩn cho dữ liệu quá trình, dữ liệu dịch vụ, quản trị mạng, đồng bộ hóa, đóng dấu thời gian và thông báo khẩn cấp.

CANopen đưa ra một số phương pháp hỗ trợ cải thiện tính năng thời gian thực trong giao tiếp. Bên cạnh cơ chế giao tiếp được mô tả ở lớp liên kết dữ liệu của CAN, CANopen cũng qui định thêm một tập hợp mối liên kết chủ/tớ được định nhằm đơn giản hóa cho người mới sử dụng. Một trong những chức năng quan trọng là phương pháp phân đoạn các khối dữ liệu lớn hơn 8 bytes. Giao thức vận chuyển sử dụng các dịch vụ có xác nhận nhằm đảm bảo lớp profile giao tiếp nhận được dữ liệu cấu hình chính xác. Chính lớp profile giao tiếp của CANopen hỗ trợ khả năng tương tác giữa các sản phẩm của nhiều nhà sản xuất khác nhau.

Dựa trên cơ sở của CAN, lớp profile giao tiếp cung cấp dịch vụ truyền kiểu dữ liệu quá trình theo sự kiện, giảm tải cho đường truyền một cách đáng kể. Đối với các ứng dụng điều khiển chuyển động, CANopen hỗ trợ việc đồng bộ hóa dữ liệu tuần hoàn và không tuần hoàn.

CANopen, DeviceNet và SDS đều sử dụng cơ chế giao tiếp hướng đối tượng và cung cấp các chức năng tương tự cho việc truyền dữ liệu thời gian thực, dữ liệu cấu hình và thông tin quản trị mạng. Tuy nhiên, DeviceNet và SDS vẫn hoạt động hướng theo kiểu liên kết nhiều hơn (*connection-oriented*), còn CANopen lại hướng nhiều theo kiểu thông báo.

Bên cạnh ứng dụng trong các hệ thống máy móc (ví dụ robot, máy công cụ, máy dệt, máy in, đóng bao bì), CANopen cũng được sử dụng trong các thiết bị điện tử y học, trong các máy xúc, máy cẩu. Một số lĩnh vực ứng dụng khác là các hệ thống thông tin hành khách trong giao thông vận tải công cộng và các hệ thống điều khiển tàu biển. Tuy vậy, lĩnh vực ứng dụng cơ bản vẫn là điều khiển máy móc kiểu phân tán.

<!-- PAGE pdf=187 book=172 -->
#### SDS

SDS (*Smart Distributed System*) nguyên thể là một phát triển riêng, được sử dụng là cơ sở hạ tầng truyền thông trong các hệ thống điều khiển phân tán (DCS) của Honeywell. Một trong các đặc tính tiêu biểu của SDS là tính năng thời gian thực, phù hợp với cả các hệ thống điều khiển có cấu trúc tập trung cũng như phân tán. Trong mỗi hệ thống đòi hỏi ít nhất phải có một máy tính điều khiển, đảm nhiệm chức năng tự động cấu hình cho tất cả các trạm khác sau khi đóng mạch. Tùy theo nhu cầu cũng có thể sử dụng đồng thời nhiều máy tính điều khiển.

SDS hoạt động chủ yếu theo cơ chế hướng sự kiện. Tuy nhiên, cũng có thể vận hành dưới chế độ quét tuần hoàn điều khiển theo thời gian (*time-driven*) hay hỏi tuần tự điều khiển theo chương trình (*polling*), trong đó dữ liệu được trao đổi giữa các trạm với một trạm trung tâm.

Lĩnh vực ứng dụng tiêu biểu của SDS cũng tương tự như CANopen, ví dụ trong các dây chuyền lắp ráp, xử lý nguyên liệu, đóng gói và phân loại sản phẩm. Dựa trên chuẩn truyền dẫn RS-485, SDS chủ yếu được sử dụng để nối mạng máy tính điều khiển trung tâm với các thiết bị ở cấp chấp hành như các khối cảm biến đa kênh, cảm biến thông minh, van khí nén, bộ đọc mã vạch, cơ cấu truyền động và giao diện vận hành.

Một vài ưu điểm của SDA là giá thành thấp, kích cỡ vật lý các mạch điện tử tương đối nhỏ, độ tin cậy cao, khả năng chẩn đoán hệ thống và sử dụng hiệu quả đường truyền. Tuy nhiên, cũng như các hệ thống dựa trên CAN khác, nhược điểm của SDS là tốc độ truyền cũng như chiều dài đường truyền không lớn lắm, chiều dài dữ liệu trong một thông báo hạn chế. Bên cạnh đó, SDS không được nhiều nhà sản xuất hỗ trợ.

Trong chế độ vận hành bình thường hệ thống được điều khiển bởi sự xuất hiện của các sự kiện. Các chức năng cảnh giới (*watchdog*) có thể thực hiện, nhằm phát hiện lỗi ở các thành viên trong mạng. SDS hỗ trợ rất tốt việc chẩn đoán các thiết bị cảm biến thông minh, cho phép người vận hành phát hiện các cảm biến cần bảo dưỡng, hoặc sắp bị hỏng. Các hiện tượng trục trặc có thể được phát hiện sớm trước khi xảy ra, vì vậy giảm đáng kể giá thành bảo trì cho hệ thống. Các thiết bị có sự cố được thay thế trong khi hệ thống vẫn tiếp tục vận hành. Một thiết bị mới có khả năng tự nhận biết tốc độ truyền và tự cấu hình. Điều này có ý nghĩa quan trọng đối với các hệ thống lớn, đặc biệt là trong các ngành công nghiệp chế biến.

<!-- PAGE pdf=188 book=173 -->
### 4.2.9 Ghi chú và tài liệu tham khảo

Tài liệu chuẩn CAN 2.0 bao gồm hai phần A và B, nhưng thực chất hai phần này không bổ sung cho nhau mà thể hiện hai phiên bản khác nhau, không nhất thiết phải tương thích của CAN. Cụ thể, phần A đưa lại nguyên bản nội dung của phiên bản 1.2, còn phần B mới chính thức thể hiện nội dung phiên bản 2.0. Điều đó có nghĩa là, các thiết bị cần phù hợp với một trong hai phần, hoặc phần A, hoặc phần B.

#### Tài liệu tham khảo

- [1] Controller Area Network protocol specification. Version 2.0, Robert Bosch GmbH 1991.
- [2] ISO 11898: *Road vehicles - Interchange of digital information - Controller Area Network (CAN) for high-speed communication.* International Standardization Organisation, 1992.
- [3] *CANopen Specification*, CAN In Automation. http://www.can-cia.de/
- [4] W. Lawrenz: *CAN Controller Area Network*. Heidelberg, 1998.
- [5] Thông tin sản phẩm: www.honeywell.com/sensing/prodinfo/sds/.

<!-- PAGE pdf=189 book=174 -->
## 4.3 DeviceNet

DeviceNet là một hệ thống bus được hãng Allen-Bradley phát triển dựa trên cơ sở của CAN, dùng nối mạng cho các thiết bị đơn giản ở cấp chấp hành. Sau này, chuẩn DeviceNet đã được chuyển sang dạng mở dưới sự quản lý của hiệp hội ODVA (*Open DeviceNet Vendor Association*) và được dự thảo chuẩn hóa IEC 62026-3.

DeviceNet không chỉ đơn thuần là chuẩn giao thức cho lớp ứng dụng của CAN, mà còn bổ sung một số chi tiết thực hiện lớp vật lý và đưa ra các phương thức giao tiếp kiểu tay đôi (*Peer-to-Peer*) hoặc chủ/tớ (*Master/Slave*). Cấu trúc mạng là đường trục/đường nhánh, trong đó chiều dài đường nhánh hạn chế dưới 6 m. Ba tốc độ truyền được qui định là 125 kbit/s, 250 kbit/s và 500 kbit/s, tương ứng với các chiều dài tối đa của đường trục là 500 m, 250 m và 100 m.

Một mạng DeviceNet cho phép ghép nối tối đa 64 trạm. Khác với CAN, mỗi thành viên trong một mạng DeviceNet được đặt một địa chỉ trong khoảng từ 0-63, được gọi là MAC-ID (*Medium Access Control Identifier*). Việc bổ sung hay bỏ đi một trạm có thể thực hiện ngay trong khi mạng còn đóng nguồn.

### 4.3.1 Cơ chế giao tiếp

Một mạng DeviceNet hoạt động dựa trên mô hình nhà sản xuất/người tiêu dùng (*producer/consumer*). Trong các bài toán điều khiển, mô hình này cho phép các hình thức giao tiếp như sau:

- *Điều khiển theo sự kiện*: Một thiết bị chỉ gửi dữ liệu mỗi khi dữ liệu có thay đổi.
- *Điều khiển theo thời gian*: Một thiết bị có thể gửi dữ liệu một cách tuần hoàn theo chu kỳ do người sử dụng đặt.
- *Gửi đồng loạt*: Thông báo được gửi đồng thời tới tất cả hoặc một nhóm các thiết bị.
- *Hỏi tuần tự*: Phương pháp cổ điển cho các hệ thống có cấu hình chủ/tớ (một trạm chủ).

Việc đặt cấu hình và tham số cho các thiết bị trong khi đưa vào hoạt động cũng như trong khi vận hành không gây ảnh hưởng đáng kể tới tính

<!-- PAGE pdf=190 book=175 -->
năng thời gian của ứng dụng điều khiển. Bên cạnh đó, có thể thực hiện chức năng thu thập dữ liệu một cách định kỳ hoặc theo nhu cầu, phục vụ các ứng dụng giao diện người máy, vẽ đồ thị và phân tích, quản lý công thức, bảo dưỡng và gỡ rối.

Mô hình nhà sản xuất/người tiêu dùng cho phép sử dụng đường truyền một cách hiệu quả. Nhiều trạm có thể đồng thời sử dụng cùng một dữ liệu gửi từ một nguồn duy nhất. Các trạm cũng có thể được đồng bộ hóa một cách đơn giản để đảm bảo tính nhất quán của dữ liệu - một trong các yêu cầu quan trọng trong các bài toán điều khiển. Hơn nữa, một hệ thống có thể chọn phương thức giao tiếp chủ/tớ hoặc tay đôi, hoặc cả hai đồng thời. Thực tế, các thiết bị có thể giao tiếp với nhau không cần sự có mặt của một trạm chủ.

### 4.3.2 Mô hình đối tượng

Lớp ứng dụng của DeviceNet được xây dựng trên cơ sở một mô hình đối tượng. Một thiết bị DeviceNet được coi là một sưu tập các đối tượng đại diện cho các thành phần của trạm. Mỗi đối tượng là một thể nghiệm (*instance*) của một trong các lớp mô tả trên *Hình 4.14*.

Mỗi đối tượng có một tập hợp các thuộc tính và chức năng dịch vụ. Các đối tượng có ý nghĩa cụ thể như sau:

- Đối tượng căn cước (*Identity Object*): Chứa các thuộc tính như mã số nhà sản xuất (*Vendor ID*), kiểu thiết bị (*Device Type*), phiên bản (*Revision*), trạng thái (*Status*), số serie (*Serial Number*) và tên sản phẩm (*Product Name*).
- Đối tượng chuyển thông báo (*Message Router Object*): Chuyển tiếp thông báo tới các đối tượng khác, thông thường không chứa thuộc tính nào có thể truy nhập qua mạng.
- Đối tượng DeviceNet (*DeviceNet Object*): Chứa các thuộc tính như địa chỉ trạm (MAC-ID), tốc độ truyền, hành động khi ngắt bus (*Bus-Off Action*), số đếm lần ngắt bus (*Bus-Off Counter*) và địa chỉ trạm chủ (*Master's MAC-ID*).
- Đối tượng ghép (*Assembly Object*): Đối tượng tùy chọn này tổng hợp thuộc tính của nhiều đối tượng ứng dụng khác nhau, để có thể gửi đồng loạt cho chúng một thông báo duy nhất.
- Đối tượng nối (*Connection Object*): Đại diện một điểm cuối của một đường nối ảo giữa hai trạm của một mạng.

<!-- PAGE pdf=191 book=176 -->
- Đối tượng tham số (*Parameter Object*): Đối tượng tùy chọn này đóng vai trò giao diện dữ liệu cấu hình của một thiết bị. Các thuộc tính bao gồm giá trị (*Value*), phạm vi (*Ranges*), chuỗi (*Strings*) và giới hạn (*Limits*).
- Đối tượng ứng dụng (*Application Object*): Đại diện cho chính chương trình ứng dụng.

> **[HÌNH VẼ - Hình 4.14: Mô hình đối tượng một trạm thiết bị DeviceNet]**
> - **Loại hình:** Sơ đồ khối mô hình đối tượng (các lớp đối tượng vẽ dạng hình elip, các thể nghiệm vẽ dạng elip nhỏ bên trong, nối với nhau bằng đường thẳng).
> - **Các thành phần & nhãn chữ trong hình:**
>   - `Application Classes` (vẽ chồng nhiều lớp elip, thể hiện có thể có nhiều lớp ứng dụng), bên trong có thể nghiệm `I/O Object`.
>   - `Parameter Class`, bên trong có thể nghiệm `Config`.
>   - `Identity Class`, bên trong có thể nghiệm `#1`.
>   - `Assembly Class` (phía trên, bên trái), bên trong có hai thể nghiệm `Config Assembly` và `I/O Assembly`.
>   - `Message Router`, bên trong có thể nghiệm `#1`.
>   - `DeviceNet Class`, bên trong có thể nghiệm `#1`.
>   - Elip lớn phía dưới cũng được ghi nhãn `Assembly Class` (trong hình in là "Assembly Class"; theo nội dung đây là các đối tượng nối/kết nối), bên trong có các thể nghiệm: `Bit Strobed I/O`, `Polled I/O`, `COS I/O`, `Explicit Msg`.
>   - `DeviceNet Network Interface` (elip ở đáy hình).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:**
>   - `Application Classes` nối với `Parameter Class` và với `Assembly Class` (trên).
>   - `Parameter Class` nối với `Assembly Class` (trên) và với `Message Router`.
>   - `Identity Class` nối với `Message Router`.
>   - `Assembly Class` (trên) nối với `Message Router` và với elip lớn phía dưới (chứa Bit Strobed I/O, Polled I/O, COS I/O, Explicit Msg).
>   - `Message Router` nối với elip lớn phía dưới và với `DeviceNet Class`.
>   - Elip lớn phía dưới nối thẳng xuống `DeviceNet Network Interface`, tức các kết nối I/O (Bit Strobed, Polled, COS) và thông báo tường minh (Explicit Msg) đi ra mạng qua giao diện mạng DeviceNet; Message Router làm trung gian chuyển thông báo tới các đối tượng Identity, Parameter, Assembly, DeviceNet.

### 4.3.3 Mô hình địa chỉ

Mỗi đối tượng chứa một số thuộc tính có thể và thực hiện một số dịch vụ có thể khai thác được trên mạng. Việc truy nhập mỗi thuộc tính hoặc sử dụng mỗi dịch vụ của một đối tượng thông qua một địa chỉ phân biệt. Mỗi địa chỉ này được cấu thành bởi địa chỉ trạm (*MAC-ID*), mã căn cước lớp đối tượng (*Object Class Identifier*), mã số đối tượng (*Instance Number*) và mã số thuộc tính/dịch vụ.

<!-- PAGE pdf=192 book=177 -->
Nguyên tắc định địa chỉ thuộc tính và dịch vụ được minh họa trên *Hình 4.15*. Khoảng giá trị cho các thành phần địa chỉ được qui định như sau:

- Địa chỉ MAC (*MAC-ID*): 0..63
- Căn cước lớp đối tượng (*Object Class Identifier*): 1..65535
- Số thứ tự thể nghiệm (*Instance Number*): 0..65535
- Số thứ tự thuộc tính (*Attribute Number*): 1..255

> **[HÌNH VẼ - Hình 4.15: Nguyên tắc định địa chỉ thuộc tính và dịch vụ DeviceNet]**
> - **Loại hình:** Sơ đồ cấu trúc mạng kết hợp mô hình đối tượng/địa chỉ.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Một đường bus nằm ngang với 4 trạm nối vào: `MAC ID #1`, `MAC ID #2` (phía trên bus), `MAC ID #3`, `MAC ID #4` (phía dưới bus).
>   - Trong trạm `MAC ID #3`: `Object Class #2` chứa `Instance #1` và `Instance #2`.
>   - Trong trạm `MAC ID #4`:
>     - `Object Class #6` chứa `Instance #1`, trong Instance #1 có `Service #1`.
>     - `Object Class #3` chứa `Instance #1` và `Instance #2`; trong Instance #2 có `Attribute #1` và `Attribute #2`.
>   - Chú thích 1: "Cấu trúc địa chỉ truy nhập thuộc tính: MAC ID#4:Object Class#3:Instance#2:Attribute#1" (mũi tên chỉ tới Attribute #1 của Instance #2 thuộc Object Class #3 trong trạm MAC ID #4).
>   - Chú thích 2: "Cấu trúc địa chỉ gọi dịch vụ: MAC ID#4:Object Class#6:Instance#1:Service#1" (mũi tên chỉ tới Service #1 của Instance #1 thuộc Object Class #6 trong trạm MAC ID #4).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Địa chỉ một thuộc tính hoặc dịch vụ được ghép theo thứ tự phân cấp: địa chỉ trạm (MAC ID) → lớp đối tượng (Object Class) → thể nghiệm (Instance) → thuộc tính (Attribute) hoặc dịch vụ (Service).

### 4.3.4 Cấu trúc bức điện

DeviceNet chỉ sử dụng dạng khung chuẩn (*Standard Frames*) của CAN. Mã căn cước dài 11 bit, được chia thành bốn lớp có cấu trúc khác nhau để phân biệt bốn nhóm thông báo, như được minh họa trong bảng 4.5.

<!-- PAGE pdf=193 book=178 -->
**Bảng 4.5: Cấu trúc mã căn cước DeviceNet**

| Bit 10 | Bit 9 | Bit 8 | Bit 7 | Bit 6 | Bit 5 | Bit 4 | Bit 3 | Bit 2 | Bit 1 | Bit 0 | Khoảng giá trị | Nhóm thông báo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | ID thông báo | ID thông báo | ID thông báo | ID thông báo | MAC ID nguồn | MAC ID nguồn | MAC ID nguồn | MAC ID nguồn | MAC ID nguồn | MAC ID nguồn | 000 - 3FF | Nhóm 1 |
| 1 | 0 | MAC ID | MAC ID | MAC ID | MAC ID | MAC ID | MAC ID | ID thông báo | ID thông báo | ID thông báo | 400 - 5FF | Nhóm 2 |
| 1 | 1 | ID thông báo | ID thông báo | ID thông báo | MAC ID nguồn | MAC ID nguồn | MAC ID nguồn | MAC ID nguồn | MAC ID nguồn | MAC ID nguồn | 600 - 7BF | Nhóm 3 |
| 1 | 1 | 1 | 1 | 1 | ID thông báo | ID thông báo | ID thông báo | ID thông báo | ID thông báo | ID thông báo | 70C - 7EF | Nhóm 4 |
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | x | x | x | x | 7F0 - 7FF | Không hợp lệ |

(Trong bảng gốc, tiêu đề chung của 11 cột bit là "Các bit của mã căn cước"; các ô "ID thông báo", "MAC ID nguồn", "MAC ID" là ô gộp trải qua các bit tương ứng: Nhóm 1 – ID thông báo 4 bit (bit 9–6), MAC ID nguồn 6 bit (bit 5–0); Nhóm 2 – MAC ID 6 bit (bit 8–3), ID thông báo 3 bit (bit 2–0); Nhóm 3 – ID thông báo 3 bit (bit 8–6), MAC ID nguồn 6 bit (bit 5–0); Nhóm 4 – ID thông báo 6 bit (bit 5–0).)

### 4.3.5 Dịch vụ thông báo

DeviceNet phân biệt hai kiểu thông báo là thông báo rõ ràng (*Explicit Messaging*) và thông báo vào/ra (*I/O-Messaging*). Đối với kiểu thông báo rõ ràng, một thông báo mang địa chỉ đầy đủ của thuộc tính cần truy cập hoặc dịch vụ cần gọi (xem mô hình đối tượng và mô hình địa chỉ). Đây là kiểu giao tiếp có yêu cầu và đáp ứng. Còn các thông báo vào/ra chỉ mang dữ liệu, được tự động gửi đi chứ không nhất thiết phải có yêu cầu.

Việc trao đổi các thông báo vào/ra thường được thực hiện trong cấu hình giao tiếp chủ/tớ, với các phương pháp như sau:

- *Polling* (Hỏi tuần tự). Trạm chủ (còn được gọi với cái tên thông dụng là bộ quét, *scanner*) gửi dữ liệu đầu ra tới từng thiết bị riêng biệt chờ đáp ứng dữ liệu đầu vào từ thiết bị này. Phương pháp này tuy có hiệu suất không cao, nhưng dễ kiểm soát và tin cậy.
- *Strobing* (Quét đồng loạt): Bộ quét (trạm chủ) gửi đồng loạt một thông báo lệnh ngắn (*Bit-Strobe*), các thiết bị liên quan cần đáp lại bằng dữ liệu đầu vào của chúng. Thứ tự các thông báo đáp ứng gửi lại bộ quét phụ thuộc vào mức ưu tiên của thông báo hoặc của trạm. Phương pháp này có hiệu suất cao đối với các thiết bị không có đầu ra (ví dụ các cảm biến). Polling và Strobing là hai phương pháp được dùng nhiều nhất.
- *Cyclic* (Tuần hoàn): Các thiết bị được đặt cấu hình để tự động gửi thông báo dữ liệu một cách định kỳ. Hình thức này đôi khi được gọi là "nhịp tim" và được sử dụng kết hợp với cơ chế *Change of State* (xem dưới đây) để chỉ thị rằng một thiết bị vẫn hoạt động bình thường.

<!-- PAGE pdf=194 book=179 -->
- *Change of State* (Thay đổi trạng thái): Dữ liệu được gửi mỗi khi giá trị của chúng thay đổi hoặc đồng hồ cảnh giới nhịp tim (*Heartbeat-Timer*) báo timeout.

Trong cơ chế giao tiếp kiểu chủ/tớ của DeviceNet, khái niệm "Predefined Master/Slave Connection Set" được dùng để chỉ một tập hợp các mối quan hệ chủ/tớ được định nghĩa trước với các dịch vụ tương ứng. Hai nhóm thông báo đầu được sử dụng với cấu trúc mã căn cước được mô tả trong bảng 4.6.

**Bảng 4.6: Mã căn cước DeviceNet trong giao tiếp chủ/tớ**

| Bit 10 | Bit 9 | Bit 8 | Bit 7 | Bit 6 | Bit 5 | Bit 4 | Bit 3 | Bit 2 | Bit 1 | Bit 0 | Thông báo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | ID thông báo | ID thông báo | ID thông báo | ID thông báo | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | **Thông báo nhóm 1** |
| 0 | 1 | 1 | 0 | 1 | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | Thông báo thay đổi trạng thái I/O của trạm tớ hoặc thông báo tuần hoàn |
| 0 | 1 | 1 | 1 | 0 | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | Thông báo đáp ứng quét bit I/O của trạm tớ |
| 0 | 1 | 1 | 1 | 1 | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | Đáp ứng của trạm tớ khi được hỏi tuần tự I/O hoặc thông báo xác nhận thay đổi trạng thái, thông báo xác nhận tuần hoàn |
| 1 | 0 | MAC-ID | MAC-ID | MAC-ID | MAC-ID | MAC-ID | MAC-ID | ID thông báo | ID thông báo | ID thông báo | **Thông báo nhóm 2** |
| 1 | 0 | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | 0 | 0 | 0 | Thông báo quét bit I/O của trạm chủ |
| 1 | 0 | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | 0 | 0 | 1 | Dự trữ sử dụng cho trạm chủ |
| 1 | 0 | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | 0 | 1 | 0 | Đáp ứng của trạm chủ với thông báo thay đổi trạng thái hoặc thông báo xác nhận tuần hoàn |
| 1 | 0 | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | MAC-ID nguồn | 0 | 1 | 1 | Thông báo đáp ứng rõ ràng (đọc hoặc ghi một số thuộc tính nhất định), hoặc đáp ứng không nối của trạm tớ (có thể dùng để gửi thông báo nhịp tim, thông báo shutdown thiết bị) |
| 1 | 0 | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | 1 | 0 | 0 | Thông báo yêu cầu rõ ràng của trạm chủ để đọc hoặc ghi một số thuộc tính nhất định |
| 1 | 0 | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | 1 | 0 | 1 | Lệnh hỏi tuần tự I/O, thay đổi trạng thái hoặc thông báo tuần hoàn của trạm chủ |
| 1 | 0 | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | 1 | 1 | 0 | Thông báo yêu cầu rõ ràng, không nối của trạm chủ để cấp phát hoặc giải phóng một đường nối (dự trữ) |
| 1 | 0 | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | MAC-ID đích | 1 | 1 | 1 | Thông báo kiểm tra sự trùng lặp địa chỉ MAC-ID |

(Trong bảng gốc, tiêu đề chung của 11 cột bit là "Các bit của mã căn cước"; các ô "ID thông báo", "MAC-ID nguồn", "MAC-ID đích", "MAC-ID" là ô gộp trải qua các bit tương ứng: nhóm 1 – ID thông báo 4 bit (bit 9–6), MAC-ID nguồn 6 bit (bit 5–0); nhóm 2 – MAC-ID 6 bit (bit 8–3), ID thông báo 3 bit (bit 2–0).)

<!-- PAGE pdf=195 book=180 -->
Bên cạnh các dịch vụ thông báo vào/ra cấp thấp, lớp ứng dụng của DeviceNet cung cấp các dịch vụ giao tiếp hướng đối tượng (thông báo rõ ràng) được liệt kê trong bảng 4.7.

**Bảng 4.7: Các dịch vụ thông báo hiện của DeviceNet (*Explicit Messaging Services*)**

| Dịch vụ | Mô tả tóm tắt |
|---|---|
| Get_Attributes_All | Yêu cầu giá trị toàn bộ thuộc tính (dữ liệu) của một đối tượng/một lớp đối tượng |
| Set_Attributes_All | Thay đổi giá trị toàn bộ thuộc tính của một đối tượng/một lớp |
| Get_Attributes_Single | Yêu cầu giá trị một thuộc tính nhất định |
| Set_Attributes_Single | Thay đổi giá trị một thuộc tính nhất định |
| Reset | Chuyển một đối tượng/một lớp sang trạng thái mặc định |
| Start | Chuyển một đối tượng/một lớp sang chế độ chạy |
| Stop | Chuyển một đối tượng/một lớp sang trạng thái dừng hoặc rỗi |
| Create | Tạo một đối tượng mới từ một lớp |
| Delete | Hủy một đối tượng |
| Apply_Attributes | Ra lệnh áp dụng các thuộc tính đã được thay đổi |
| Find_Next_Object_Instance | Cung cấp danh sách các Instance-ID của các đối tượng đã tạo thuộc một lớp nhất định |
| Error Response | Báo lỗi (đáp ứng một yêu cầu thông báo hiện) |
| Save | Cất giữ các giá trị thuộc tính của một đối tượng/một lớp |
| Restore | Hồi phục các giá trị thuộc tính của một đối tượng/một lớp đã được cất giữ, hoặc đặt giá trị mặc định ban đầu cho chúng |
| No Operation (NOP) | Gọi thao tác trống (No Operation) của một đối tượng (với mục đích kiểm tra sự tồn tại của đối tượng) |
| Get_Member | Yêu cầu giá trị một thành viên của một thuộc tính kiểu phức hợp (mảng hoặc cấu trúc) |
| Set_Member | Thay đổi giá trị một thành viên của một thuộc tính kiểu phức hợp |
| Insert_Member | Bổ sung một thành viên vào một thuộc tính |
| Remove_Member | Tách một thành viên khỏi một thuộc tính |

<!-- PAGE pdf=196 book=181 -->
### 4.3.6 Ghi chú và tài liệu tham khảo

Về cơ bản, DeviceNet dựa trên cơ sở của CAN. Vì vậy trước hết các tài liệu tham khảo về CAN cũng có ý nghĩa đối với DeviceNet. Lưu ý rằng, DeviceNet chỉ sử dụng dạng khung chuẩn với mã căn cước 11 bit. Về chi tiết các thông báo và dịch vụ cũng như kỹ thuật truyền dẫn ở lớp vật lý cần tham khảo tài liệu chuẩn [1] của ODVA. Bên cạnh đó, các tài liệu hướng dẫn sử dụng và tài liệu giới thiệu sản phẩm của Rockwell Automation (Allen-Bradley) cũng chứa nhiều thông tin về cấu hình mạng, cáp truyền và các linh kiện mạng khác.

#### Tài liệu tham khảo

- [1] ODVA: *DeviceNet Specifications*, Release 2.0, Open DeviceNet Vendor Association Inc., 1997.
- [2] Rockwell Automation: *Manuals On-line, DataDisc 1*. Rockwell International Corporation, Inc. 1999.

<!-- PAGE pdf=197 book=182 -->
## 4.4 Modbus

Modbus là một giao thức do hãng Modicon (sau này thuộc AEG và Schneider Automation) phát triển. Theo mô hình ISO/OSI thì Modbus thực chất là một chuẩn giao thức và dịch vụ thuộc lớp ứng dụng, vì vậy có thể được thực hiện trên các cơ chế vận chuyển cấp thấp như TCP/IP, MAP (*Manufacturing Message Protocol*), Modbus Plus và ngay cả qua đường truyền nối tiếp RS-232.

Modbus định nghĩa một tập hợp rộng các dịch vụ phục vụ trao đổi dữ liệu quá trình, dữ liệu điều khiển và dữ liệu chẩn đoán. Tất cả các bộ điều khiển của Modicon đều sử dụng Modbus là ngôn ngữ chung. Modbus mô tả quá trình giao tiếp giữa một bộ điều khiển với các thiết bị khác thông qua cơ chế yêu cầu/đáp ứng. Vì lý do đơn giản nên Modbus có ảnh hưởng tương đối mạnh đối với các hệ PLC của các nhà sản xuất khác. Cụ thể, trong mỗi PLC người ta cũng có thể tìm thấy một tập hợp con các dịch vụ đã đưa ra trong Modbus. Đặc biệt trong các hệ thống thu thập dữ liệu và điều khiển giám sát (SCADA), Modbus hay được sử dụng trên các đường truyền RS-232 ghép nối giữa các thiết bị dữ liệu đầu cuối (PLC, PC, RTU) với thiết bị truyền dữ liệu (Modem).

### 4.4.1 Cơ chế giao tiếp

Cơ chế giao tiếp ở Modbus phụ thuộc vào hệ thống truyền thông cấp thấp. Cụ thể, có thể phân chia ra hai loại là mạng Modbus chuẩn và Modbus trên các mạng khác (ví dụ TCP/IP, Modbus Plus, MAP).

#### Mạng Modbus chuẩn

Các cổng Modbus chuẩn trên các bộ điều khiển của Modicon cũng như một số nhà sản xuất khác sử dụng giao diện nối tiếp RS-232C. Các bộ điều khiển này có thể được nối mạng trực tiếp hoặc qua modem. Các trạm Modbus giao tiếp với nhau qua cơ chế chủ/tớ (Master/Slave), trong đó chỉ một thiết bị chủ có thể chủ động gửi yêu cầu, còn các thiết bị tớ sẽ đáp ứng bằng dữ liệu trả lại hoặc thực hiện một hành động nhất định theo như yêu cầu. Các thiết bị chủ thông thường là các máy tính điều khiển trung tâm và các thiết bị lập trình, trong khi các thiết bị tớ có thể là PLC hoặc các bộ điều khiển số chuyên dụng khác.

<!-- PAGE pdf=198 book=183 -->
Một trạm chủ có thể gửi thông báo yêu cầu tới riêng một trạm tớ nhất định, hoặc gửi thông báo đồng loạt (broadcast) tới tất cả các trạm tớ. Chỉ trong trường hợp nhận được yêu cầu riêng, các trạm tớ mới gửi thông báo đáp ứng trả lại trạm chủ. Trong một thông báo yêu cầu có chứa địa chỉ trạm nhận, mã hàm dịch vụ bên nhận cần thực hiện, dữ liệu đi kèm và thông tin kiểm lỗi.

#### Modbus trên các mạng khác

Với một số mạng như Modbus Plus và MAP sử dụng Modbus là giao thức cho lớp ứng dụng, các thiết bị có thể giao tiếp theo cơ chế riêng của mạng đó. Ví dụ trong giao tiếp tay đôi (*Peer-to-Peer*), mỗi bộ điều khiển có thể đóng vai trò là chủ hoặc tớ trong các lần giao dịch (một chu kỳ yêu cầu-đáp ứng) khác nhau. Một trạm có thể cùng một lúc có quan hệ logic với nhiều đối tác, vì vậy nó có thể đồng thời đóng vai trò là chủ và tớ trong các giao dịch khác nhau.

Nhìn nhận ở mức giao tiếp thông báo, giao thức Modbus vẫn tuân theo nguyên tắc chủ/tớ mặc dù phương pháp giao tiếp mạng cấp thấp có thể là tay đôi. Khi một bộ điều khiển gửi một yêu cầu thông báo thì nó đóng vai trò là chủ và chờ đợi đáp ứng từ một thiết bị tớ. Ngược lại, một bộ điều khiển sẽ đóng vai trò là tớ nếu nó nhận được thông báo yêu cầu từ một trạm khác và phải gửi trả lại đáp ứng.

#### Chu trình yêu cầu-đáp ứng

Giao thức Modbus định nghĩa khuôn dạng của thông báo yêu cầu cũng như của thông báo đáp ứng, như được minh họa trên *Hình 4.16*.

Một thông báo yêu cầu bao gồm các phần sau:

- Địa chỉ trạm nhận yêu cầu (0-247), trong đó 0 là địa chỉ gửi đồng loạt.
- Mã hàm gọi chỉ thị hành động trạm tớ cần thực hiện theo yêu cầu. Ví dụ, mã hàm 03 yêu cầu trạm tớ đọc nội dung các thanh ghi lưu dữ và trả lại kết quả.
- Dữ liệu chứa các thông tin bổ sung mà trạm tớ cần cho việc thực hiện hàm được gọi. Trong trường hợp đọc thanh ghi, dữ liệu này chỉ rõ thanh ghi đầu tiên và số lượng các thanh ghi cần đọc.
- Thông tin kiểm lỗi giúp trạm tớ kiểm tra độ vẹn toàn của nội dung thông báo nhận được.

<!-- PAGE pdf=199 book=184 -->
> **[HÌNH VẼ - Hình 4.16: Chu trình yêu cầu-đáp ứng Modbus]**
> - **Loại hình:** Sơ đồ chu trình trao đổi thông báo / Khung bức điện (cấu trúc thông báo yêu cầu và đáp ứng).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Khối bên trái, nhãn phía trên: "Thông báo yêu cầu từ master". Gồm 4 trường xếp từ trên xuống: `Địa chỉ thiết bị`, `Mã hàm`, `Dữ liệu` (ô lớn nhất), `Kiểm soát lỗi`.
>   - Khối bên phải, nhãn phía dưới: "Thông báo đáp ứng từ slave". Gồm 4 trường giống hệt, xếp từ trên xuống: `Địa chỉ thiết bị`, `Mã hàm`, `Dữ liệu`, `Kiểm soát lỗi`.
>   - Hai mũi tên cong lớn: một mũi tên phía trên đi từ khối trái (master) sang khối phải (slave); một mũi tên phía dưới đi từ khối phải (slave) quay trở lại khối trái (master).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Minh họa chu trình yêu cầu-đáp ứng khép kín: master gửi thông báo yêu cầu tới slave, slave gửi lại thông báo đáp ứng cho master. Thông báo yêu cầu và đáp ứng có cùng khuôn dạng 4 phần theo thứ tự: Địa chỉ thiết bị → Mã hàm → Dữ liệu → Kiểm soát lỗi.

Thông báo đáp ứng cũng bao gồm các thành phần giống như thông báo yêu cầu. Địa chỉ ở đây là của chính trạm tớ đã thực hiện yêu cầu và gửi lại đáp ứng. Trong trường hợp bình thường, mã hàm được giữ nguyên như trong thông báo yêu cầu và dữ liệu chứa kết quả thực hiện hành động, ví dụ nội dung hoặc trạng thái các thanh ghi. Nếu xảy ra lỗi, mã hàm quay lại được sửa để chỉ thị đáp ứng là một thông báo lỗi, còn dữ liệu mô tả chi tiết lỗi đã xảy ra. Phần kiểm lỗi giúp trạm chủ xác định độ chính xác của nội dung thông báo nhận được.

### 4.4.2 Chế độ truyền

Khi thực hiện Modbus trên các mạng khác như Modbus Plus hoặc MAP, các thông báo Modbus được đưa vào các khung theo giao thức vận chuyển/liên kết dữ liệu cụ thể. Ví dụ, một lệnh yêu cầu đọc nội dung các thanh ghi có thể được thực hiện giữa hai bộ điều khiển ghép nối qua Mobus Plus.

Đối với các thiết bị ghép nối qua mạng Modbus chuẩn, có thể sử dụng một trong hai chế độ truyền là ASCII hoặc RTU. Người sử dụng lựa chọn chế độ theo ý muốn, cùng với các tham số truyền thông qua cổng nối tiếp

<!-- PAGE pdf=200 book=185 -->
như tốc độ truyền, parity chẵn/lẻ, v.v... Chế độ truyền cũng như các tham số phải giống nhau đối với tất cả các thành viên của một mạng Modbus.

#### Chế độ ASCII

Khi các thiết bị trong một mạng Modbus chuẩn giao tiếp với chế độ ASCII (*American Standard Code for Information Interchange*), mỗi byte trong thông báo được gửi thành hai ký tự ASCII 7 bit, trong đó mỗi ký tự biểu diễn một chữ số hex. Ưu điểm của chế độ truyền này là nó cho phép một khoảng thời gian trống tối đa một giây giữa hai ký tự mà không gây ra lỗi. Cấu trúc một ký tự khung gửi đi được thể hiện như sau:

| Start | 0 | 1 | 2 | 3 | 4 | 5 | 6 | P | Stop |
|---|---|---|---|---|---|---|---|---|---|

> **[HÌNH VẼ - (không đánh số): Cấu trúc một ký tự khung ở chế độ ASCII]**
> - **Loại hình:** Khung ký tự (frame layout).
> - **Các thành phần & nhãn chữ trong hình:** 10 ô liền nhau: `Start`, `0`, `1`, `2`, `3`, `4`, `5`, `6`, `P`, `Stop`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Thứ tự từ trái sang phải: 1 bit khởi đầu (Start), 7 bit dữ liệu đánh số 0 đến 6 (bit 0 thấp nhất gửi trước), bit parity `P`, bit kết thúc `Stop`.

Mỗi ký tự khung bao gồm

- 1 bit khởi đầu (Startbit)
- 7 bit biểu diễn một chữ số hex của byte cần gửi dưới dạng ký tự ASCII (0-9 và A-F), trong đó bit thấp nhất được gửi đi trước
- 1 bit parity chẵn/lẻ, nếu sử dụng parity
- 1 bit kết thúc (Stopbit) nếu sử dụng parity hoặc 2 bit kết thúc nếu không sử dụng parity

#### Chế độ RTU

Khi các thiết bị trong một mạng Modbus chuẩn được đặt chế độ RTU (*Remote Terminal Unit*), mỗi byte trong thông báo được gửi thành một ký tự 8 bit. Ưu điểm chính của chế độ truyền này so với chế độ ASCII là hiệu suất cao hơn. Tuy nhiên, mỗi thông báo phải được truyền thành một dòng liên tục. Cấu trúc một ký tự khung gửi đi được thể hiện như sau:

| Start | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | P | Stop |
|---|---|---|---|---|---|---|---|---|---|---|

> **[HÌNH VẼ - (không đánh số): Cấu trúc một ký tự khung ở chế độ RTU]**
> - **Loại hình:** Khung ký tự (frame layout).
> - **Các thành phần & nhãn chữ trong hình:** 11 ô liền nhau: `Start`, `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `P`, `Stop`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Thứ tự từ trái sang phải: 1 bit khởi đầu (Start), 8 bit dữ liệu đánh số 0 đến 7 (bit 0 thấp nhất gửi trước), bit parity `P`, bit kết thúc `Stop`.

Mỗi ký tự khung bao gồm

- 1 bit khởi đầu (*start bit*)
- 8 bit của byte thông báo cần gửi, trong đó bit thấp nhất được gửi đi trước
- 1 bit parity chẵn/lẻ nếu sử dụng parity và
- 1 bit kết thúc (*stop bit*) nếu sử dụng parity hoặc 2 bit kết thúc nếu không sử dụng parity.

<!-- PAGE pdf=201 book=186 -->
### 4.4.3 Cấu trúc bức điện

Một thông báo Modbus bao gồm nhiều thành phần và có chiều dài có thể khác nhau. Trong một mạng Modbus chuẩn, nếu một trong hai chế độ truyền (ASCII hoặc RTU) được chọn, một thông báo sẽ được đóng khung. Mỗi khung bao gồm nhiều ký tự khung có cấu trúc như được mô tả ở phần trên. Các ký tự này sẽ được truyền đi liên tục thành dòng ở chế độ RTU, hoặc có thể gián đoạn với khoảng cách thời gian tối đa một giây ở chế độ ASCII. Mục đích của việc đóng khung là để đánh dấu khởi điểm và kết thúc của một thông báo, cũng như bổ sung thông tin kiểm lỗi. Trường hợp thông báo không được truyền trọn vẹn có thể phát hiện được và báo lỗi.

Hai chế độ truyền ASCII và RTU không những chỉ khác nhau ở cách mã hóa thông tin gửi đi và cấu trúc ký tự khung, mà còn khác nhau ở cấu trúc một bức điện gửi đi - hay nói cách khác là cấu trúc khung thông báo, cũng như biện pháp kiểm lỗi.

Trong một mạng khác như MAP hay Modbus Plus, giao thức mạng có qui định riêng về cấu trúc khung thông báo. Hình thức định địa chỉ và phương thức truyền cũng hoàn toàn do giao thức mạng cụ thể định nghĩa, vì vậy phần địa chỉ nằm trong một thông báo Modbus có thể trở nên không cần thiết trong quá trình truyền dẫn. Tuy nhiên, một địa chỉ Modbus sẽ được chuyển đổi thành một địa chỉ trạm tương ứng của mạng phía dưới.

#### Khung ASCII

Trong chế độ ASCII, một thông báo bắt đầu với dấu hai chấm (:), tức ký tự ASCII 3A, và kết thúc bằng hai dấu quay lại-xuống dòng (CRLF), tức hai ký tự ASCII 0D và 0A (*Hình 4.17*). Mỗi byte trong thông báo được truyền đi bằng hai ký tự ASCII, vì vậy các ký tự được phép xuất hiện trong các phần còn lại của khung là 0-9 và A-F.

| Khởi đầu | Địa chỉ | Mã hàm | Dữ liệu | Mã LCR | Kết thúc |
|---|---|---|---|---|---|
| 1 Ký tự<br>: | 2 Ký tự | 2 Ký tự | n Ký tự | 2 Ký tự | 2 Ký tự<br>CR + LF |

> **[HÌNH VẼ - Hình 4.17: Khung thông báo Modbus chế độ ASCII]**
> - **Loại hình:** Khung bức điện (dạng bảng 6 trường).
> - **Các thành phần & nhãn chữ trong hình:** Các trường từ trái sang phải với độ dài:
>   - `Khởi đầu`: 1 Ký tự, là dấu `:` (ASCII 3A)
>   - `Địa chỉ`: 2 Ký tự
>   - `Mã hàm`: 2 Ký tự
>   - `Dữ liệu`: n Ký tự
>   - `Mã LCR`: 2 Ký tự (ghi trong hình là "LCR", tức mã kiểm lỗi LRC)
>   - `Kết thúc`: 2 Ký tự, `CR + LF`
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Thứ tự truyền từ trái sang phải: Khởi đầu (:) → Địa chỉ → Mã hàm → Dữ liệu → Mã kiểm lỗi → Kết thúc (CR + LF). Mỗi byte được mã hóa thành 2 ký tự ASCII.

Mỗi thiết bị tham gia mạng có trách nhiệm liên tục theo dõi đường truyền và phát hiện sự xuất hiện của dấu hai chấm. Khi dấu hai chấm nhận được thì hai ký tự tiếp theo sẽ mang địa chỉ của thiết bị được yêu cầu nhận thông báo hoặc thiết bị đã gửi thông báo đáp ứng. Khoảng cách thời

<!-- PAGE pdf=202 book=187 -->
gian tối đa cho phép giữa hai ký tự trong một thông báo là một giây. Nếu vượt quá giá trị này, bên nhận sẽ coi là lỗi.

Khung ASCII sử dụng phương pháp LRC (*Longitudinal Redundancy Check*) để cho việc kiểm lỗi. Chi tiết về phương pháp này sẽ được mô tả trong chương mục tiếp theo (*Bảo toàn dữ liệu*).

#### Khung RTU

Trong chế độ RTU, một thông báo bắt đầu với một khoảng trống yên lặng tối thiểu là 3.5 thời gian ký tự. Thực tế, người ta chọn thời gian đó bằng một số nguyên lần thời gian ký tự, như được biểu thị bằng dãy (- - - -) trên *Hình 4.18*. Ô đầu tiên được truyền sẽ là 8 bit địa chỉ, sau đó đến 8 bit mã hàm, một số byte tùy ý dữ liệu và cuối cùng là thông tin kiểm lỗi CRC. Sau khi truyền ký tự cuối của mã CRC, khung thông báo cũng phải được kết thúc bằng một khoảng trống yên lặng tối thiểu là 3.5 thời gian ký tự, trước khi bắt đầu một thông báo mới. Thực chất, khoảng trống kết thúc của một thông báo cũng có thể chính là phần khởi đầu bắt buộc của thông báo tiếp theo.

| Khởi đầu | Địa chỉ | Mã hàm | Dữ liệu | Mã CRC | Kết thúc |
|---|---|---|---|---|---|
| (- - - -) | 8 bit | 8 bit | n x 8 bit | 16 bit | (- - - -) |

> **[HÌNH VẼ - Hình 4.18: Khung thông báo Modbus chế độ RTU]**
> - **Loại hình:** Khung bức điện (dạng bảng 6 trường).
> - **Các thành phần & nhãn chữ trong hình:** Các trường từ trái sang phải với độ dài:
>   - `Khởi đầu`: `(- - - -)` – khoảng trống yên lặng (tối thiểu 3.5 thời gian ký tự)
>   - `Địa chỉ`: 8 bit
>   - `Mã hàm`: 8 bit
>   - `Dữ liệu`: n x 8 bit
>   - `Mã CRC`: 16 bit
>   - `Kết thúc`: `(- - - -)` – khoảng trống yên lặng
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Thứ tự truyền từ trái sang phải: khoảng lặng khởi đầu → Địa chỉ (8 bit) → Mã hàm (8 bit) → Dữ liệu (n x 8 bit) → Mã CRC (16 bit) → khoảng lặng kết thúc. Khác với khung ASCII, khung RTU không dùng ký tự đánh dấu mà dùng khoảng lặng, và kiểm lỗi bằng CRC 16 bit thay cho LRC.

Khác với chế độ ASCII, toàn bộ khung thông báo RTU phải được truyền thành một dòng liên tục. Nếu một khoảng trống yên lặng lớn hơn 1.5 thời gian ký tự xuất hiện trước khi truyền xong toàn bộ khung, thiết bị nhận sẽ hủy bỏ thông báo chưa đầy đủ đó và cho rằng byte tiếp theo sẽ là địa chỉ của một thông báo mới.

#### Địa chỉ

Phần địa chỉ trong một khung thông báo bao gồm hai ký tự (ASCII) hoặc tám bit (RTU). Các giá trị địa chỉ hợp lệ nằm trong khoảng 0-247, trong đó địa chỉ 0 dành riêng cho các thông báo gửi đồng loạt tới tất cả các trạm tớ. Nếu Modbus được sử dụng trên một mạng khác, có thể phương thức gửi đồng loạt không được hỗ trợ, hoặc được thay thế bằng một phương pháp khác. Ví dụ, Modbus Plus sử dụng một cơ sở dữ liệu toàn cục, được cập nhật trong mỗi chu kỳ quay vòng token.

<!-- PAGE pdf=203 book=188 -->
Một thiết bị chủ sử dụng ô địa chỉ để chỉ định thiết bị tớ nhận thông báo yêu cầu. Sau khi thực hiện yêu cầu, thiết bị tớ đưa địa chỉ của mình vào khung thông báo đáp ứng, nhờ vậy thiết bị chủ có thể xác định thiết bị tớ nào đã trả lời. Trong một mạng Modbus chuẩn chỉ có một trạm chủ duy nhất, vì thế ô địa chỉ không cần thiết phải chứa cả địa chỉ trạm gửi và trạm nhận.

#### Mã hàm

Giống như địa chỉ, phần mã hàm trong một khung thông báo bao gồm hai ký tự (ASCII) hoặc tám bit (RTU). Các giá trị hợp lệ nằm trong khoảng từ 1-255, trong đó các mã hàm trong thông báo yêu cầu chỉ được phép từ 1-127. Tuy nhiên, hầu hết các thiết bị chỉ hỗ trợ một phần nhỏ số hàm trên và một số mã hàm được dữ trữ cho sau này. Một số hàm tiêu biểu được liệt kê trong bảng 4.8.

Khi một thông báo gửi từ thiết bị chủ tới một thiết bị tớ, mã hàm chỉ định hành động mà thiết bị tớ cần thực hiện. Khi thiết bị tớ trả lời, nó cũng dùng chính mã hàm đó trong thông báo đáp ứng bình thường. Trong trường hợp xảy ra lỗi, mã hàm trả lại sẽ là mã hàm trong yêu cầu với bit cao nhất được đặt bằng 1 và phần dữ liệu sẽ chứa thông tin chi tiết về lỗi đã xảy ra.

#### Dữ liệu

Trong một thông báo yêu cầu, nội dung phần dữ liệu nói lên chi tiết hành động mà bên nhận cần thực hiện.Ví dụ trong một yêu cầu đọc các thanh ghi thì phần dữ liệu chứa thông tin về địa chỉ thanh ghi đầu tiên, số lượng các thanh ghi cần đọc và chiều dài thực tế của chính phần dữ liệu.

Trong trường hợp bình thường, phần dữ liệu trong thông báo đáp ứng sẽ chứa kết quả của hành động đã thực hiện, ví dụ nội dung các thanh ghi đã đọc. Nếu xảy ra lỗi, phần dữ liệu chứa mã ngoại lệ, nhờ đó mà thiết bị chủ xác định hành động tiếp theo cần thực hiện. Lưu ý rằng, một số hàm không đòi hỏi tham số, vì vậy phần dữ liệu có thể trống.

<!-- PAGE pdf=204 book=189 -->
**Bảng 4.8: Các hàm Modbus được các bộ điều khiển Modicon hỗ trợ**

| Mã | Tên hàm | 384 | 484 | 584 | 884 | M84 | 984 |
|---|---|---|---|---|---|---|---|
| 01 | Read Coil Status | X | X | X | X | X | X |
| 02 | Read Input Status | X | X | X | X | X | X |
| 03 | Read Holding Registers | X | X | X | X | X | X |
| 04 | Read Input Registers | X | X | X | X | X | X |
| 05 | Force Single Coil | X | X | X | X | X | X |
| 06 | Preset Single Register | X | X | X | X | X | X |
| 07 | Read Exception Status | X | X | X | X | X | X |
| 08 | Diagnostics | X | X | X | X | X | X |
| 09 | Program 484 |  | X |  |  |  |  |
| 10 | Poll 484 |  | X |  |  |  |  |
| 11 | Fetch Comm. Event Ctr. | X |  | X |  |  | X |
| 12 | Fetch Comm. Event Log | X |  | X |  |  | X |
| 13 | Program Controller | X |  | X |  |  | X |
| 14 | Poll Controller | X |  | X |  |  | X |
| 15 | Force Multiple Coils | X | X | X | X | X | X |
| 16 | Preset Multiple Registers | X | X | X | X | X | X |
| 17 | Report Slave ID | X | X | X | X | X | X |
| 18 | Program 884/M84 |  |  |  | X | X |  |
| 19 | Reset Comm. Link |  |  |  | X | X |  |
| 20 | Read General Reference |  |  | X |  |  | X |
| 21 | Write General Reference |  |  | X |  |  | X |
| 22 | Mask Write 4X Register |  |  |  |  |  | (1) |
| 23 | Read/Write 4X Registers |  |  |  |  |  | (1) |
| 24 | Read FIFO Queue |  |  |  |  |  | (1) |

(1) Hàm chỉ được 984-785 hỗ trợ

### 4.4.4 Bảo toàn dữ liệu

Mạng Modbus chuẩn sử dụng hai biện pháp bảo toàn dữ liệu ở hai mức: kiểm soát khung thông báo và kiểm soát ký tự khung. Đối với hai chế độ truyền ASCII hay RTU, có thể lựa chọn kiểm tra bit chẵn/lẻ cho từng ký tự khung. Hơn thế nữa, cả khung thông báo lại được kiểm soát một lần nữa bằng mã LRC (chế độ ASCII) hoặc mã CRC (chế độ RTU).

<!-- PAGE pdf=205 book=190 -->
Khi đặt cấu hình cho một thiết bị chủ, có thể chọn một khoảng thời gian timeout mà nó có thể chờ đợi đáp ứng từ trạm tớ. Khoảng thời gian này cần phải đủ lớn để bất cứ thiết bị tớ nào cũng có thể trả lời trong điều kiện bình thường. Trường hợp thiết bị tớ phát hiện lỗi ở thông báo yêu cầu, nó sẽ không trả lời. Vì thế thiết bị chủ cũng tự động nhận biết lỗi và chương trình chủ sẽ có trách nhiệm thực hiện các hành động cần thiết. Lưu ý rằng, một thông báo gửi tới địa chỉ một trạm không tồn tại cũng sẽ gây ra timeout.

Các mạng khác như MAP hoặc Modbus Plus sử dụng biện pháp kiểm lỗi riêng cho cả khung (bao gồm cả nội dung thông báo Modbus), vì vậy các ô CRC hoặc LRC không được đưa vào trong khung thông báo Modbus nguyên bản. Trong trường hợp xảy ra lỗi truyền, giao thức mạng cụ thể sẽ báo với thiết bị gửi và cho phép thực hiện gửi lại. Nếu thông báo được gửi tới đích nhưng trạm tớ không thể trả lời, lỗi timeout cũng sẽ được chương trình chủ phát hiện.

#### Kiểm soát LRC

Trong chế độ ASCII, phần thông tin kiểm lỗi của khung thông báo dựa trên phương pháp LRC (*Longitudinal Redundancy Check*). Dãy bit nguồn được áp dụng để tính mã LRC bao gồm phần địa chỉ, mã hàm và phần dữ liệu. Các ô khởi đầu cũng như kết thúc khung không tham gia vào tính toán. Mã LRC ở đây dài 8 bit (truyền hai ký tự ASCII), được tính bằng cách cộng đại số toàn bộ các byte của dãy bit nguồn (không để ý tới tràn), sau đó lấy phần bù hai của kết quả.

#### Kiểm soát CRC

Mã CRC được áp dụng trong chế độ RTU dài 16 bit. Đa thức phát được sử dụng G = 1010 0000 0000 0001. Khi đưa vào khung thông báo, byte thấp của mã CRC được gửi đi trước, tiếp sau là byte cao.

### 4.4.5 Modbus Plus

Modbus Plus là một hệ thống bus dựa trên giao thức Modbus, phục vụ nối mạng ở cấp trường cũng như ở cấp điều khiển. Một trong những ưu điểm của Modbus Plus là giá thành thấp, dễ lắp đặt và đưa vào vận hành.

Modbus Plus sử dụng đôi dây xoắn là môi trường truyền. Chiều dài cáp dẫn tối đa là 500m không cần bộ lặp. Với kỹ thuật truyền dẫn RS-485, tốc

<!-- PAGE pdf=206 book=191 -->
độ truyền có thể lên tới 1 Mbit/s. Kỹ thuật điều khiển truy nhập môi trường ở đây là Token-Passing.

#### Khung Modbus trên mạng Modbus Plus

Khác với mạng Modbus chuẩn, các thông báo Modbus được gửi trên mạng Modbus Plus được đóng thành các khung LLC (*Logical Link Control*). Mỗi khung LLC lại được lớp MAC (*Medium Access Control*) bổ sung các thông tin như địa chỉ trạm gửi và trạm nhận cũng như số lượng byte được truyền. Trước khi mã hóa bit, một khung MAC lại được đóng gói thành một bức điện HDLC (*High-level Data Link Control*). Quá trình xử lý giao thức và cấu trúc các khung liên quan được minh họa trên *Hình 4.19*.

> **[HÌNH VẼ - Hình 4.19: Khung thông báo Modbus trên Modbus Plus]**
> - **Loại hình:** Khung bức điện (sơ đồ đóng gói khung nhiều tầng).
> - **Các thành phần & nhãn chữ trong hình:** 4 khung xếp từ trên xuống, các trường liệt kê từ trái sang phải:
>   - **Thông báo Modbus:** `SLAVE ADDRESS` | `FUNCTION CODE` | `DATA`
>   - **Khung LLC:** `OUTPUT PATH` | `ROUTER COUNTER` | `TRANS SEQUENCE` | `ROUTING PATH` | `MODBUS MESSAGE`
>   - **Khung MAC:** `DEST ADDRESS` | `SOURCE ADDRESS` | `MAC FUNCTION` | `BYTE COUNT` | `LLC FIELD`
>   - **Khung HDLC:** `PREAMBLE` | `OPENING FLAG` | `BROADCAST ADDRESS` | `MAC/LLC FIELD` | `CRC` | `CLOSING FLAG`
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Các mũi tên chỉ xuống và các đường dẫn hình phễu cho thấy quá trình đóng gói từ trên xuống: toàn bộ Thông báo Modbus (SLAVE ADDRESS + FUNCTION CODE + DATA) được đặt vào trường `MODBUS MESSAGE` của khung LLC; toàn bộ khung LLC (từ OUTPUT PATH đến MODBUS MESSAGE) được đặt vào trường `LLC FIELD` của khung MAC; toàn bộ khung MAC (từ DEST ADDRESS đến LLC FIELD) được đặt vào trường `MAC/LLC FIELD` của khung HDLC, nằm giữa `BROADCAST ADDRESS` và `CRC`. Khung HDLC mở đầu bằng PREAMBLE, OPENING FLAG và kết thúc bằng CRC, CLOSING FLAG.

Các ô trên *Hình 4.19* có ý nghĩa cụ thể như sau:

- *Output Path* (1 Byte): Đường dẫn đầu ra, chỉ thị một kênh logic của trạm chủ, có vai trò trong việc dồn kênh/phân kênh.
- *Router Counter* (1 Byte): Số đếm các router mà khung thông báo đã đi qua.
- *Transaction Sequence Number* (1 Byte): Mã số phiên giao dịch (một phiên giao dịch có thể bao gồm nhiều bức điện).
- *Routing Path* (5 Byte): Mã số đường dẫn, chứa thông tin chọn đường đi tối ưu trong một hệ thống liên mạng.

<!-- PAGE pdf=207 book=192 -->
- *Destination Address* (1 Byte): Địa chỉ đích (trạm Modbus Plus)
- *Source Address* (1 Byte): Địa chỉ nguồn ( trạm Modbus Plus)
- *MAC Function* (1 Byte): Mã hàm điều khiển truy nhập môi trường
- *Byte Count* (2 Byte): Số lượng byte trong phần LLC được truyền
- *Preamble* (1 Byte): Dãy bit báo hiệu đầu khung
- *Opening Flag*(1 Byte): Cờ mở đầu khung
- *Broadcast Address* (1 Byte): Địa chỉ gửi đồng loạt
- *CRC* (2 Byte): Mã CRC kiểm lỗi
- *Closing Flag* (1 Byte): Cờ báo hiệu kết thúc khung.

Địa chỉ Modbus được thiết bị gửi chuyển đổi thành mã đường dẫn (*routing path*). Phần CRC của thông báo Modbus không được gửi kèm, bởi vì biện pháp bảo toàn dữ liệu CRC cũng sẽ được thực hiện ở cấp HDLC bên dưới. Các phần còn lại của thông báo được giữ nguyên.

### 4.4.6 Ghi chú và tài liệu tham khảo

Modbus thực chất không phải là một hệ thống bus đầy đủ, mà chỉ là giao thức thuộc lớp ứng dụng. Vì vậy khó có thể nói phạm vi ứng dụng của Modbus chỉ dừng ở cấp điều khiển hay cấp trường. Trong tài liệu chuẩn của hãng Modicon như trích dẫn dưới đây, giao thức Modbus được mô tả khá chi tiết. Tuy nhiên, người đọc sẽ có cảm giác một mạng Modbus chuẩn chỉ được xây dựng trên đường truyền nối tiếp RS-232. Từ đó có thể suy diễn rằng Modbus hầu như chỉ phục vụ cách ghép nối điểm-điểm, ví dụ phục vụ việc lập trình cũng như đặt tham số cho các bộ điều khiển qua một máy tính cá nhân. Thực tế, một mạng Modbus chuẩn có thể sử dụng chuẩn truyền dẫn RS-485, hỗ trợ ghép nối nhiều điểm. Lưu ý rằng, kỹ thuật truyền dẫn ở lớp vật lý không ảnh hưởng tới giao thức ở các lớp trên và vì vậy không ảnh hưởng tới cấu trúc bức điện như đã mô tả.

#### Tài liệu tham khảo

- [1] *Modicon Modbus Protocol Reference Guide PI-MBUS-300*, Rev. J. Modicon, Inc. (Schneider Automation), 1996.

<!-- PAGE pdf=208 book=193 -->
## 4.5 INTERBUS

INTERBUS là một phát triển riêng của hãng Phoenix Contact, nhưng đã nhanh chóng thành công trên cả phương diện ứng dụng và chuẩn hóa. Ưu thế đặc biệt của INTERBUS là khả năng kết mạng nhiều chủng loại thiết bị khác nhau và giá thành vừa phải, trong khi các đặc tính thời gian không thua kém các hệ thống khác. INTERBUS có thể dùng xuyên suốt cho một hệ thống tự động hóa phân tán phức tạp, không phụ thuộc vào mô hình phân cấp. Tuy nhiên, trọng tâm ứng dụng của INTERBUS nằm ở cấp chấp hành trong các hệ thống tự động hóa xí nghiệp, vì vậy được xếp vào phạm trù bus cảm biến/chấp hành. Đặc biệt, kết hợp với xu hướng điều khiển dùng máy tính cá nhân, INTERBUS là một giải pháp rất đáng quan tâm.

### 4.5.1 Kiến trúc giao thức

Tập giao thức INTERBUS được cấu trúc thành ba lớp tương ứng với mô hình ISO/OSI: lớp vật lý, lớp liên kết dữ liệu và lớp ứng dụng.

Lớp vật lý qui định phương pháp mã hóa bit, kỹ thuật truyền dẫn tín hiệu và giao diện về mặt điện học cũng như cơ học giữa một thiết bị mạng với môi trường truyền thông. Bên cạnh đó, lớp vật lý cũng đưa ra qui định về các yếu tố thời gian như tốc độ truyền, độ rung (*jitter*), v.v...

Lớp liên kết dữ liệu có vai trò đảm bảo việc truyền dữ liệu tin cậy, chính xác. Lớp liên kết dữ liệu của INTERBUS hỗ trợ cả hai loại dữ liệu phổ biến ở cấp cảm biến/chấp hành là các dữ liệu quá trình mang tính chất tuần hoàn và các dữ liệu tham số mang tính chất không định kỳ.

Phần chính của lớp ứng dụng của INTERBUS có tên là PMS (*Peripheral Message Specification*). Giống như FMS ở PROFIBUS, PMS thực chất cũng là một tập con của MMS. Chính vì vậy, các dịch vụ thuộc lớp 7 của INTERBUS về cơ bản tương thích với các dịch vụ của PROFIBUS-FMS.

Kiến trúc giao thức của INTERBUS được xây dựng nhằm hỗ trợ tối đa việc trao đổi dữ liệu giữa một bộ điều khiển trung tâm với các vào/ra phân tán, các thiết bị cảm biến và cơ cấu chấp hành. Dữ liệu được phân chia thành hai loại là dữ liệu quá trình được trao đổi tuần hoàn và dữ liệu tham số chỉ được trao đổi khi cần thiết. Phụ thuộc vào kiểu dữ liệu cần trao đổi mà tập giao thức của INTERBUS cũng được phân chia thành hai nhóm có độ phức tạp khác nhau, như được minh họa trên *Hình 4.20*.

<!-- PAGE pdf=209 book=194 -->
Giao thức cơ sở cho cả hai kiểu trao đổi dữ liệu nói trên được gọi là giao thức vào/ra tuần hoàn thuộc một lớp con của lớp liên kết dữ liệu, có tên là BLL (*Basic Link Layer*). Thông qua giao diện lập trình (API), các chương trình ứng dụng có thể sử dụng các dịch vụ cao cấp PMS, hoặc sử dụng trực tiếp các dịch vụ trao đổi dữ liệu thuần túy của lớp BLL.

> **[HÌNH VẼ - Hình 4.20: Kiến trúc giao thức INTERBUS]**
> - **Loại hình:** Mô hình kiến trúc giao thức phân lớp (đối chiếu với mô hình OSI).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Trên cùng: hình elip "Chương trình ứng dụng", nối với khối bên dưới bằng mũi tên hai chiều.
>   - Khối trên cùng (ứng với lớp "User"): ba ô giao diện `DTI`, `SGI`, `MXI` nằm trên thanh `API`.
>   - Bên dưới API, phía phải xếp chồng từ trên xuống: `ALI`, `PMS`, `LLI`, `PDL`; phía trái là khối `PDC` với các mũi tên hai chiều (đi xuống và đi lên) nối giữa API và BLL.
>   - Tiếp theo là thanh `BLL` trải toàn bộ chiều rộng, dưới cùng là thanh `PHY`.
>   - Cột bên phải đánh số lớp OSI: `User` (ứng với DTI/SGI/MXI/API/ALI), `7` (ứng với PMS, LLI), `2` (ứng với PDL, BLL), `1` (ứng với PHY).
>   - Bảng chú giải bên phải: DTI – Data Interface; SGI – Signal Interface; MXI – Mailbox Interface; API – Aplication Programming Interface; PDC – Process Data Channel; ALI – Application Layer Interface; PMS – Peripheral Message Specification; LLI – Lower Layer Interface; PDL – Peripherals Data Link; BLL – Basic Link Layer; PHY – Physical Layer.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Chương trình ứng dụng truy nhập qua API (với các giao diện DTI, SGI, MXI). Có hai đường trao đổi dữ liệu: (1) kênh dữ liệu quá trình PDC đi trực tiếp từ API xuống lớp BLL (trao đổi dữ liệu thuần túy, tuần hoàn); (2) đường qua ALI → PMS (lớp 7) → LLI → PDL → BLL (lớp 2) dùng cho các dịch vụ cao cấp PMS. Lớp vật lý PHY (lớp 1) nằm dưới cùng; INTERBUS không có các lớp 3–6.

### 4.5.2 Cấu trúc mạng và kỹ thuật truyền dẫn

Một hệ thống INTERBUS có cấu trúc mạch vòng, trong đó mỗi thành viên đều đóng vai trò tích cực trên một đường truyền khép kín. Thực chất, phương pháp truy nhập bus được sử dụng là kết hợp giữa Master/Slave và TDMA, sẽ được giới thiệu chi tiết trong một chương mục sau. Một trạm chủ duy nhất đóng vai trò kiểm soát toàn bộ hoạt động giao tiếp của cả hệ thống, còn các trạm khác được phân chia một khoảng thời gian thích hợp để trao đổi dữ liệu với trạm chủ và các trạm khác.

INTERBUS cho phép sử dụng cấu trúc mạch vòng phân cấp. Mạch vòng chứa trạm chủ được gọi là mạch vòng chính. Từ mạch vòng chính có thể mở rộng thêm các hệ thống mạch vòng phụ qua các bộ nối đặc biệt (*bus terminal module*). Trong thực tế phổ biến là cấu trúc hai cấp mạch vòng, như được minh họa trên *Hình 4.21*. Một mạch vòng phụ có thể mang tính

<!-- PAGE pdf=210 book=195 -->
chất cục bộ, gọi là bus cục bộ hay bus ngoại vi, thường được sử dụng để ghép nối các module vào/ra trong nội bộ một tủ điện. Mặt khác, một mạch vòng phụ cũng có thể ghép nối các thiết bị ở xa qua một khoảng cách tương đối lớn (bus lắp đặt hoặc bus xa).

Một điểm đặc biệt là cả đường đi và đường về của mạch vòng đều được đặt trong một cáp truyền duy nhất đi qua tất cả các trạm, tạo ra cảm giác là mạng có cấu trúc đường thẳng hoặc cấu trúc cây.

> **[HÌNH VẼ - Hình 4.21: Cấu trúc mạng INTERBUS tiêu biểu]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (mạch vòng phân cấp hai cấp).
> - **Các thành phần & nhãn chữ trong hình:**
>   - `Bus master` (khối trên cùng), có mũi tên chỉ đường đi xuống và đường về đi lên trong cùng một cáp.
>   - Mạch vòng chính (bus xa) chạy dọc theo chiều đứng qua các trạm/bộ nối, kết thúc ở khối dưới cùng; khoảng cách giữa hai trạm trên mạch vòng chính ghi `max. 400m`.
>   - Ba `Bộ nối bus` (bus terminal module) trên mạch vòng chính, từ đó rẽ ra các mạch vòng phụ:
>     - Nhánh phải phía trên: `bus ngoại vi (bus cục bộ)`, `max. 10m` (tổng chiều dài), khoảng cách giữa hai module liền kề `max. 1.5m`; gồm 3 module.
>     - Nhánh trái: `bus xa`, khoảng cách giữa hai thiết bị `max. 400m`; gồm 2 thiết bị.
>     - Nhánh phải phía dưới: `bus lắp đặt`, `max. 50m`; gồm 3 thiết bị.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Bus master điều khiển mạch vòng chính; dữ liệu đi qua lần lượt các trạm rồi quay về master. Mỗi mạch vòng phụ nối với mạch vòng chính qua một bộ nối bus; đường đi và đường về của mỗi mạch vòng (chính và phụ) nằm trong cùng một cáp, đi tới trạm cuối rồi quay ngược lại, nên nhìn bề ngoài giống cấu trúc đường thẳng/cây.

Cách ghép nối điểm-điểm cũng như cấu trúc mạch vòng ở INTERBUS cho phép sử dụng nhiều loại đường truyền khác nhau, ví dụ cáp đôi dây xoắn, cáp quang, hồng ngoại, v.v... Tuy nhiên, đôi dây xoắn kết hợp với chuẩn truyền dẫn RS-485 vẫn là kỹ thuật được sử dụng rộng rãi nhất. Như vậy, trên mỗi cáp truyền giữa hai thiết bị sẽ có tổng cộng năm dây dẫn, kể cả một dây trung hòa điện áp đất. Các độ dài tối đa đưa trên hình vẽ tiêu

<!-- PAGE pdf=211 book=196 -->
biểu đối với cáp đôi dây xoắn. Với tốc độ truyền là 500 kbit/s, khoảng cách tối đa giữa hai thiết bị là 400 m. Mỗi thiết bị đóng vai trò như một bộ lặp trên mạch vòng, giúp cho chiều dài tổng cộng của một hệ thống INTERBUS có thể lên tới 13 km. Để còn có thể bao quát và vận hành dễ dàng, tổng số trạm được hạn chế ở con số 256. Như một số hệ thống khác sử dụng chuẩn RS-485, phương pháp mã hóa bit được sử dụng ở đây cũng là NRZ.

Bên cạnh tính cởi mở trong việc sử dụng các môi trường truyền thông khác nhau, cấu trúc mạch vòng ở INTERBUS còn mang lại một số ưu điểm quan trọng khác. Thứ nhất, nó cho phép truyền dữ liệu hai chiều toàn phần, bởi một trạm vừa có thể nhận và gửi dữ liệu đồng thời (*full-duplex*). Thứ hai, khả năng tự chẩn đoán hệ thống tốt hơn rất nhiều so với cấu trúc đường thẳng. Trong một hệ thống có cấu trúc đường thẳng, lỗi do sự cố tại một trạm hay sự cố trên đường dây rất khó định vị. Ngược lại, một lỗi xảy ra trong cấu trúc mạch vòng sẽ được hai trạm kế cận phát hiện. Hơn thế nữa, trong nhiều trường hợp lỗi một hệ thống mạch vòng có khả năng tự phân đoạn thành hai phần độc lập về mặt điện học và việc giao tiếp chỉ bị gián đoạn kể từ vị trí bị lỗi. Tiếp theo, cấu trúc mạch vòng phân cấp cho phép việc bổ sung hoặc tách thiết bị ra khỏi hệ thống mạng đang không ảnh hưởng tới sự hoạt động của các thiết bị còn lại. Qua các phần tử ghép nối có thể kiểm soát việc liên kết với các mạch vòng phụ từ trạm chủ trung tâm. Cấu trúc mạch vòng tích cực cũng cho phép định địa chỉ tự động dựa theo vị trí vật lý của một trạm trên mạch vòng. Việc bảo dưỡng, sửa chữa, mở rộng hệ thống nhờ vậy trở nên đơn giản hơn rất nhiều.

Trong môi trường dễ cháy nổ, một thể loại INTERBUS khác là INTERBUS-Loop có thể ghép nối dễ dàng với một hệ thống INTERBUS. INTERBUS-Loop sử dụng phương pháp mã hóa bit Manchester, cho phép đồng tải nguồn cho các thiết bị qua hai dây dẫn mang tín hiệu.

### 4.5.3 Cơ chế giao tiếp

Cơ chế giao tiếp của INTERBUS dựa trên phương pháp truy nhập bus phân chia thời gian TDMA (*Time Division Multiple Access*), kết hợp với sự kiểm soát chủ/tớ. Khác với kiểu truyền thông báo áp dụng trong đại đa số các hệ thống bus trường, INTERBUS sử dụng một phương pháp truyền đặc biệt gọi là khung tổng hợp (*summation frame*) hoặc thanh ghi dịch

<!-- PAGE pdf=212 book=197 -->
chuyển (*shift register*). *Hình 4.22* minh họa khái quát nguyên tắc làm việc theo cơ chế này.

Trong một chu kỳ bus, trạm chủ sẽ đọc từ bộ nhớ đệm và gửi trong một khung tổng hợp các dữ liệu đầu ra của tất cả các trạm. Theo một chiều xoay vòng được qui định sẵn, khung tổng hợp hay thanh ghi dịch chuyển đó sẽ lần lượt tới từng trạm. Mỗi thiết bị được cấp phát một khe thời gian tương ứng với một "khoang" trong thanh ghi để thực hiện chức năng trao đổi dữ liệu. Khoảng thời gian đó cho phép một trạm đọc dữ liệu đầu vào hoặc/và ghi dữ liệu đầu ra trong khoang riêng. Thời gian tổng cộng mà tất cả các trạm cần sẽ tương đương với chiều dài của khung tổng hợp.

> **[HÌNH VẼ - Hình 4.22: Nguyên tắc làm việc của INTERBUS]**
> - **Loại hình:** Sơ đồ khối nguyên lý (thanh ghi dịch chuyển trên mạch vòng).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Khối `Master` bên trái, chứa hai `Thanh ghi` (mỗi thanh ghi gồm 6 ô) ở trên và dưới, giữa là vùng nét đứt `Bộ nhớ ảnh quá trình`.
>   - Bốn trạm tớ: `Slave 1`, `Slave 2` (hàng trên), `Slave 3`, `Slave 4` (hàng dưới); mỗi trạm có một thanh ghi 6 ô.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Mạch vòng khép kín theo chiều mũi tên: Thanh ghi (trên) của Master → Slave 1 → Slave 2 → (đi xuống) → Slave 3 → Slave 4 → Thanh ghi (dưới) của Master. Các thanh ghi của các trạm nối tiếp nhau tạo thành một thanh ghi dịch chuyển lớn; dữ liệu đầu ra được dịch từ master qua các trạm, đồng thời dữ liệu đầu vào của các trạm được dịch về master và lưu vào bộ nhớ ảnh quá trình.

Khi khung tổng hợp đi hết một vòng và quay trở lại, trạm chủ đã đưa dữ liệu đầu ra tới tất cả các trạm và đồng thời nhận được ảnh của toàn bộ dữ liệu đầu vào. Nếu thủ tục trên diễn ra không có lỗi, trạm chủ sẽ gửi một bức điện ngắn, đặc biệt tới lần lượt các trạm để báo hiệu kết thúc một chu kỳ bus và cho phép các thiết bị cập nhật dữ liệu quá trình một cách (gần như) đồng thời.

<!-- PAGE pdf=213 book=198 -->
Bên cạnh dữ liệu quá trình mang tính chất tuần hoàn, một trạm cũng có thể gửi hoặc nhận kèm dữ liệu tham số khi cần thiết nội trong khe thời gian cho phép. Mỗi thành viên có nhu cầu trao đổi dữ liệu tham số sẽ được cấp một khe thời gian dài từ 2-16 Byte. Một khối dữ liệu lớn sẽ được cắt ra nhiều phần nhỏ để lần lượt gửi kèm theo dữ liệu quá trình, vì thế không ảnh hưởng đáng kể tới việc trao đổi dữ liệu tuần hoàn. Sau mỗi chu kỳ bus, một phần khối dữ liệu tham số được truyền xong. Việc chia nhỏ khối dữ liệu thành các phần nhỏ tại trạm gửi cũng như việc lắp ghép các phần nhỏ trở lại tại trạm nhận thuộc chức năng của lớp liên kết dữ liệu, người sử dụng không cần can thiệp tới. Nguyên tắc truyền kết hợp dữ liệu quá trình và dữ liệu tham số được minh họa trên *Hình 4.23*.

> **[HÌNH VẼ - Hình 4.23: Giao thức truyền INTERBUS]**
> - **Loại hình:** Khung bức điện (khung tổng hợp INTERBUS qua nhiều chu kỳ bus).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Hàng chính (chu kỳ 1), thứ tự từ trái sang phải: `Loop-back` | `Dữ liệu quá trình` (`Trạm 1`) | `Dữ liệu quá trình` (`Trạm 2`) | `Dữ liệu quá trình` + `Dữ liệu tham số 1` (cùng thuộc `Trạm 3`) | `Chu kỳ 1` (phần giữa, nét đứt, lược bỏ các trạm) | `Dữ liệu tham số 1` (`Trạm n -1`) | `Dữ liệu quá trình` (`Trạm n`) | `FCS`.
>   - Xếp chồng phía trên các ô dữ liệu tham số của Trạm 3 và Trạm n-1, ứng với các chu kỳ tiếp theo: `Dữ liệu tham số 2` – `Chu kỳ 2` – `Dữ liệu tham số 2`; `Dữ liệu tham số 3` – `Chu kỳ 3` – `Dữ liệu tham số 3`; ... (dấu chấm, nét đứt); `Dữ liệu tham số m` – `Chu kỳ m` – `Dữ liệu tham số m`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Mỗi chu kỳ bus truyền một khung tổng hợp bắt đầu bằng từ Loop-back, tiếp theo là khoang dữ liệu của từng trạm (Trạm 1 … Trạm n) và kết thúc bằng FCS. Dữ liệu quá trình được truyền đầy đủ trong mọi chu kỳ; các trạm có dữ liệu tham số (ví dụ Trạm 3, Trạm n-1) có thêm một khoang dữ liệu tham số, trong đó khối dữ liệu tham số lớn được chia thành các phần 1, 2, 3, …, m và gửi lần lượt qua các chu kỳ 1, 2, 3, …, m.

Có thể nói, tính năng thời gian thực của một hệ thống INTERBUS thể hiện qua các yếu tố sau. Thứ nhất, trình tự các trạm tham gia truy nhập bus hoàn toàn được xác định trước. Thứ hai, căn cứ vào lượng dữ liệu cần trao đổi của các trạm có thể xác định được chu kỳ bus một cách tương đối chính xác. Tiếp theo, cách sử dụng khung tổng hợp quay vòng cho phép giảm thiểu phần thông tin giao thức bổ trợ. Cùng với yếu tố này, chế độ truyền hai chiều toàn phần của mạch vòng cho phép tăng hiệu suất truyền một cách đáng kể so với các hệ thống bus khác. Hơn thế nữa, phương pháp truyền khung tổng hợp đảm bảo tính đồng bộ của các dữ liệu vào/ra. Đây là một khía cạnh kỹ thuật quan trọng trong các bài toán điều khiển, bởi các thiết bị nhận được dữ liệu đầu ra và gửi dữ liệu đầu vào đồng loạt nội trong một vòng quét.

<!-- PAGE pdf=214 book=199 -->
### 4.5.4 Cấu trúc bức điện

Phần trên đã trình bày, INTERBUS thực hiện truyền khung tổng hợp sử dụng thanh ghi dịch chuyển. Dữ liệu đầu ra quá trình cho các thiết bị ngoại vi được trạm chủ đưa vào bộ nhớ đệm đầu ra tương ứng với thứ tự vật lý của các trạm trên mạch vòng.

Như minh họa trên *Hình 4.24*, một khung truyền tuần hoàn bắt đầu với một dãy 16 bit, gọi là từ loopback. Từ loopback sẽ phải đi qua tất cả các trạm và là thông tin được đọc trở lại trạm chủ sau cùng. Như vậy, sự vẹn toàn của từ loopback cũng cơ bản nói lên độ tin cậy của đường truyền và tính sẵn sàng của các trạm.

> **[HÌNH VẼ - Hình 4.24: Cấu trúc khung giao thức INTERBUS (lớp 2)]**
> - **Loại hình:** Khung bức điện.
> - **Các thành phần & nhãn chữ trong hình:** Các ô theo thứ tự từ trái sang phải, kèm kích thước:
>   - `Loopback` – 2 Byte
>   - `Dữ liệu sử dụng` – 0-512 Byte
>   - `CRC` – 2 Byte
>   - `CNTR` – 2 Byte
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Khung bắt đầu bằng từ loopback 16 bit, tiếp theo là dữ liệu sử dụng (dữ liệu vào/ra quá trình và dữ liệu tham số), kết thúc bằng 32 bit FCS gồm 16 bit CRC và 16 bit CNTR (thông tin trạng thái lỗi).

Sau từ loopback là phần dữ liệu sử dụng, bao gồm dữ liệu vào/ra quá trình và dữ liệu tham số. Cuối phần dữ liệu là 32 bit thông tin kiểm lỗi khung FCS, trong đó 16 bit đầu là mã CRC và 16 bit sau (CNTR) chứa thông tin chi tiết về trạng thái lỗi. Do cấu trúc liên kết điểm-điểm, cơ chế kiểm lỗi luôn được thực hiện giữa hai thiết bị kế cận. Mỗi trạm đều có trách nhiệm kiểm lỗi dựa trên phương pháp CRC và thông báo trạng thái lỗi qua 16 bit CNTR của ô FCS.

Bên cạnh chu trình truyền dữ liệu sử dụng mô tả trên đây, một chu trình nhận dạng cũng được định nghĩa trong lớp liên kết dữ liệu của INTERBUS. Chu trình này phục vụ cho việc quản trị, cấu hình bus. Mỗi trạm thiết bị có một mã căn cước (lớp 2) mang thông tin về kiểu thiết bị cũng như số lượng dữ liệu sử dụng. Trong một chu kỳ nhận dạng, trạm chủ đọc thông tin này từ tất cả các trạm khác và dựa trên cơ sở đó để thiết lập cấu hình khung tổng hợp cho chu trình truyền dữ liệu.

Trong việc truyền dẫn ở lớp 1, INTERBUS sử dụng chế độ không đồng bộ với thủ tục start/stop. Khung giao thức ở lớp 2 được chia thành các ký tự 8 bit, kể cả từ loopback và các ô CRC, CNTR. Mỗi ký tự được bổ sung 5 bit, bao gồm các bit khởi đầu và kết thúc cũng như các thông tin bổ trợ khác như kiểu bức điện, kiểu và thứ tự chu trình. *Hình 4.25* minh họa cấu trúc các bức điện được xây dựng ở lớp 1 của INTERBUS.

<!-- PAGE pdf=215 book=200 -->
> **[HÌNH VẼ - Hình 4.25: Cấu trúc bức điện INTERBUS (lớp 1)]**
> - **Loại hình:** Khung bức điện (chuỗi bit ở lớp vật lý).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Hàng tiêu đề, từ trái sang phải: `Thông báo trạng thái` | `Bức điện dữ liệu` | `Bức điện dữ liệu` | `Bức điện dữ liệu` (tiếp tục, có dấu ngắt ở cuối).
>   - Chuỗi bit tương ứng:
>     - Thông báo trạng thái: `1 1 0 1 0` `1 1 0 1 0` (hai thông báo trạng thái, mỗi thông báo 5 bit).
>     - Bức điện dữ liệu thứ nhất: `1 1 1 0` `Loop...` `0`.
>     - Bức điện dữ liệu thứ hai: `1 1 1 0` `...back` `0`.
>     - Bức điện dữ liệu thứ ba: `1 1 1 0` `Byte dữ liệu` `0`.
>   - Chú thích bên trái (cho 5 bit của thông báo trạng thái, từ bit đầu tiên): `Start bit`, `Kiểu chu trình`, `Thứ tự chu trình`, `Kiểu bức điện`, `Stop bit` (bit thứ 5).
>   - Chú thích bên phải (cho bức điện dữ liệu): 4 bit đầu là `Start bit`, `Kiểu chu trình`, `Thứ tự chu trình`, `Kiểu bức điện`; bit cuối cùng sau byte dữ liệu là `Stop bit`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Mỗi thông báo trạng thái dài 5 bit (start bit, kiểu chu trình, thứ tự chu trình, kiểu bức điện, stop bit), không mang dữ liệu lớp 2. Mỗi bức điện dữ liệu gồm 8 bit dữ liệu (một ký tự của khung lớp 2, ví dụ hai nửa của từ loopback "Loop..." và "...back", hoặc một byte dữ liệu) được bổ sung 5 bit: start bit, kiểu chu trình, thứ tự chu trình, kiểu bức điện ở đầu và stop bit ở cuối, tổng cộng 13 bit.

Trong thời gian không thực hiện truyền dữ liệu sử dụng, trạm chủ lấp khoảng trống bằng các thông báo trạng thái. Mỗi thông báo trạng thái này dài 5 bit, không mang dữ liệu lớp 2 mà chỉ có vai trò đảm bảo hoạt động tích cực của đường truyền. Nếu thời gian rỗi của đường truyền lớn hơn 20ms, tất cả các trạm sẽ coi như hệ thống bị lỗi. Trong trường hợp đó, các thiết bị sẽ tự chuyển về một trạng thái an toàn qui định sẵn.

### 4.5.5 Dịch vụ giao tiếp

Các đặc tính giao thức cũng như cấu trúc mạng INTERBUS cho phép kết hợp truyền dữ liệu vào/ra tuần hoàn và truyền thông báo không tuần hoàn. Bên cạnh hiệu suất sử dụng đường truyền cao và tính năng thời gian thực thì sự đơn giản trong giao diện sử dụng cũng đóng một vai trò quan trọng đối với một hệ thống bus trường. Tương ứng với hai kiểu dữ liệu, INTERBUS cung cấp cho các chương trình ứng dụng hai giao diện sử dụng khác nhau.

#### Dịch vụ truyền tuần hoàn

Đối với dữ liệu quá trình, trạm chủ có trách nhiệm tự động cập nhật nhờ các dịch vụ truyền của lớp hai. Các chương trình ứng dụng sử dụng dữ liệu tuần hoàn chỉ cần sử dụng bộ nhớ đệm vào/ra của trạm chủ để đọc các đầu vào cũng như đưa các dữ liệu ra mà không cần thiết phải quan tâm tới giao thức mạng cấp thấp. Thực sự, một chương trình ứng dụng như điều khiển quá trình không cần quan tâm tới cơ chế vào/ra cụ thể (qua bus hay qua các module vào/ra tập trung). Hình thức truy nhập trực tiếp bộ nhớ không những đơn giản hóa cách sử dụng, mà còn đơn giản hóa thủ tục xử lý giao thức phức tạp. Đối với các thiết bị có thể tự do lập trình như máy tính cá nhân, có thể truy nhập trực tiếp dữ liệu quá trình ở vùng

<!-- PAGE pdf=216 book=201 -->
nhớ DPM (Dual-Port Memory) qua các giao diện phần mềm chuẩn hóa như DDE, OPC và Open Control.

#### Dịch vụ truyền thông báo PMS

Bên cạnh dịch vụ trao đổi dữ liệu tuần hoàn cấp thấp, một hệ thống có tính năng mở cần hỗ trợ các dịch vụ ứng dụng cao cấp, chuẩn hóa. Như ở phần trên đã giới thiệu sơ bộ, PMS (*Peripheral Message Specification*) là một tập con các dịch vụ của chuẩn MMS được INTERBUS cung cấp qua lớp ứng dụng. Nếu so sánh với PROFIBUS-FMS thì PMS cũng có thể được coi là một tập con các dịch vụ tương thích với FMS.

Tổng cộng khoảng 25 dịch vụ được định nghĩa trong PMS cho phép đơn giản hóa việc giao tiếp với các thiết bị trường thông minh. Số lượng các dịch vụ có thể được mở rộng cho một số loại thiết bị. Các dịch vụ tiêu biểu bao gồm:

- *Context Management*: Thiết lập và giám sát các mối liên kết truyền thông.
- *Variable Access*: Đọc và ghi các biến quá trình hoặc tham số
- *Program Invocation*: Nạp chương trình, khởi động và kết thúc chương trình

Do đặc tính mạch vòng và do việc thực hiện liên tục các chu trình truyền dữ liệu, mỗi trạm có thể vừa đóng vai trò là server cung cấp các dịch vụ PMS hoặc là client sử dụng các dịch vụ mà các trạm khác cung cấp.

Với các bộ điều khiển khả trình (PLC), việc khai thác các dịch vụ PMS không thông qua bộ nhớ đệm vào/ra, mà qua các khối chức năng giao tiếp. Bên cạnh đó, các dịch vụ giao tiếp có thể được định nghĩa trong khi thiết lập cấu hình hệ thống và sau đó được kích hoạt thông qua các lệnh logic đơn giản.

### 4.5.6 Ghi chú và tài liệu tham khảo

Tính đến thời điểm năm 2002, INTERBUS được xếp hàng đầu trên thế giới nếu tính số lượng thiết bị đã được cài đặt (> 3.000.000). Sau các quá trình chuẩn hóa trong phạm vi nước Đức (DIN 19258) và châu Âu (EN 50254), INTERBUS đã được chuẩn hóa quốc tế trong IEC 61158 vào cuối năm 1999.

<!-- PAGE pdf=217 book=202 -->
Bên cạnh các tài liệu chuẩn về INTERBUS thì các trang Web của hãng Phoenix Contact (www.phoenixcontact.com) cũng như của Câu lạc bộ INTERBUS (www.INTERBUSclub.com) cung cấp tương đối đầy đủ các thông tin về kỹ thuật và các sản phẩm INTERBUS.

Liên quan chặt chẽ với INTERBUS là kiến trúc điều khiển mở mang tên Open Control do Câu lạc bộ INTERBUS đưa ra. Từ một vài năm gần đây, Câu lạc bộ INTERBUS phối hợp với các công ty hỗ trợ INTERBUS và Microsoft đã tiến hành chiến dịch quảng bá giải pháp "PC-based Control" dựa trên các sản phẩm INTERBUS, kiến trúc Open Control và các hệ thống phần mềm của Microsoft. Tài liệu tham khảo về Open Control cũng tìm thấy dưới địa chỉ Internet của Câu lạc bộ INTERBUS.

#### Tài liệu tham khảo

- [1] Chuẩn châu Âu EN 50254 (1997): *High efficiency communication subsystem for smal data packages.*
- [2] Chuẩn IEC 61158 (Part 2-6): *Digital data communications for measurement and control - Fieldbus for use in industrial control systems.*
- [3] INTERBUS Club: *INTERBUS System Technology Basics.*

<!-- PAGE pdf=218 book=203 -->
## 4.6 AS-i

AS-i (*Actuator Sensor Interface*) là kết quả phát triển hợp tác của 11 hãng sản xuất các thiết bị cảm biến và cơ cấu chấp hành có tên tuổi trong công nghiệp, trong đó có Siemens AG, Festo KG, Pepperl & Fuchs GmbH. Như tên gọi của nó phần nào diễn tả, mục đích sử dụng duy nhất của AS-I là kết nối các thiết bị cảm biến và chấp hành số với cấp điều khiển. Từ một thực tế là hơn 80% cảm biến và cơ cấu chấp hành trong một hệ thống máy móc làm việc với các biến logic, cho nên việc nối mạng chúng trước phải đáp ứng được yêu cầu về giá thành thấp cũng như lắp đặt, vận hành và bảo dưỡng đơn giản. Vì thế, các tính năng kỹ thuật được đặt ra là:

- Khả năng đồng tải nguồn, tức dữ liệu và dòng nuôi cho toàn bộ các cảm biến và một phần lớn các cơ cấu chấp hành phải được truyền tải trên cùng một cáp hai dây.
- Phương pháp truyền phải thật bền vững trong môi trường công nghiệp nhưng không đòi hỏi cao về chất lượng đường truyền
- Cho phép thực hiện cấu trúc mạng đường thẳng cũng như hình cây
- Các thành phần giao diện mạng có thể thực hiện với giá cả rất thấp
- Các bộ nối phải nhỏ, gọn, đơn giản và giá cả rất hợp lý.

Với các hệ thống bus đã có, các yêu cầu trên chưa được đáp ứng một cách thỏa đáng. Đó chính là động lực cho việc hợp tác phát triển hệ bus mới AS-i. Thế mạnh của AS-i là sự đơn giản trong thiết kế, lắp đặt và bảo dưỡng cũng như giá thành thấp, nhờ một phương pháp truyền thông đặc biệt cũng như một kỹ thuật điện cơ mới.

*Hình 4.26* minh họa mạng thiết bị cảm biến và cơ cấu chấp hành sử dụng AS-i đối chiếu với các phương pháp khác. Hình bên trái là cách nối dây điểm-điểm cổ điển, trong đó một bộ điều khiển như PLC đóng vai trò là nút trung tâm trong cấu trúc hình sao. Việc thay thế cách ghép nối cổ điển này bằng một hệ thống bus để có thể thực hiện theo hai phương pháp sau:

- Sử dụng bus trường nối PLC với các thiết bị vào/ra phân tán (b)
- Sử dụng một hệ thống bus như AS-i nối PLC trực tiếp với các cảm biến và cơ cấu chấp hành (a).

<!-- PAGE pdf=219 book=204 -->
> **[HÌNH VẼ - Hình 4.26: Ghép nối cảm biến và cơ cấu chấp hành số với AS-i]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (so sánh ba phương pháp ghép nối).
> - **Các thành phần & nhãn chữ trong hình:**
>   - a) `Nối điểm-điểm cổ điển`: khối `PLC` gồm các module `PS`, `CPU` và các module vào/ra; 4 dây riêng rẽ đi từ các đầu nối của module vào/ra tới 4 thiết bị `Cảm biến/cơ cấu chấp hành`.
>   - b) `Bus trường với vào/ra phân tán`: khối `PLC với giao diện bus trường` (`PS`, `CPU`); một đường bus rẽ nhánh tới hai trạm `Vào/ ra phân tán` (mỗi trạm gồm nhiều module có hàng đầu nối); mỗi trạm vào/ra phân tán nối dây riêng tới 3 thiết bị `Cảm biến/cơ cấu chấp hành`.
>   - c) `AS-Interface`: khối `PLC với giao diện AS-i` (`PS`, `CPU`); một đường cáp duy nhất đi xuống, rẽ nhánh trực tiếp tới 4 thiết bị `Cảm biến/cơ cấu chấp hành` (mỗi thiết bị vẽ có phần giao diện AS-i gắn liền).
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** (a) Cấu trúc hình sao với PLC là nút trung tâm, mỗi cảm biến/cơ cấu chấp hành cần một dây riêng; (b) bus trường nối PLC với các thiết bị vào/ra phân tán, từ đó vẫn nối dây điểm-điểm tới cảm biến/cơ cấu chấp hành; (c) AS-i nối PLC trực tiếp với các cảm biến và cơ cấu chấp hành qua một cáp bus chung (cấu trúc đường thẳng/cây).

### 4.6.1 Kiến trúc giao thức

Kiến trúc giao thức của AS-i phản ánh đặc điểm của các hoạt động giao tiếp giữa một bộ điều khiển với các thiết bị cảm biến và cơ cấu chấp hành số là hạn chế ở việc trao đổi dữ liệu thuần túy và lượng dữ liệu trao đổi rất nhỏ. Để nâng cao hiệu suất và đơn giản hóa việc thực hiện các vi mạch, toàn bộ việc xử lý giao thức được gói gọn chỉ trong lớp 1 (lớp vật lý) theo mô hình OSI.

Trong phạm vi lớp vật lý, AS-i đưa ra một phương pháp mã hóa bit hoàn toàn mới để thích hợp với đường truyền 2 dây đồng tải nguồn và không dựa vào chuẩn truyền dẫn RS-485 thông dụng ở các hệ thống bus khác. Bên cạnh qui định về giao diện vật lý của các thành phần mạng, chức năng điều khiển truy nhập bus và bảo toàn dữ liệu cũng được thực hiện ở lớp 1. Như một số hệ thống bus cấp thấp khác, AS-i sử dụng phương pháp chủ/tớ thuần túy để điều khiển truy nhập bus. Trong khi đó, chức năng bảo toàn dữ liệu lại dựa vào phương pháp bit chẵn lẻ kết hợp với cách mã hóa bit, như sẽ được trình bày trong một mục sau.

<!-- PAGE pdf=220 book=205 -->
### 4.6.2 Cấu trúc mạng và cáp truyền

Cấu trúc của một mạng AS-i có thể lựa chọn tùy ý theo yêu cầu kỹ thuật cũng như đặc điểm vị trí và phạm vi đi dây, vì thế việc thiết kế cấu hình và thực hiện dự án trở nên dễ dàng. Ví dụ, có thể chọn cấu trúc đường thẳng (*daisy-chain* hoặc *trunk-line/drop-line*), hoặc cấu trúc cây như một mạng cung cấp điện bình thường. Các thành viên tham gia có thể được phân bố đều trên đường truyền, hoặc có thể sắp xếp theo nhóm và ghép nối qua đường trục hoặc đường nhánh. Không giống như các hệ thống khác có cấu trúc bus, AS-i không yêu cầu sử dụng trở đầu cuối.

Trong một mạng AS-i có một trạm chủ duy nhất đóng vai trò kiểm soát toàn bộ hoạt động giao tiếp trong mạng, như được minh họa trên *Hình 4.27*. Trạm chủ này có thể là một máy tính điều khiển như PLC, PC hay CNC, hoặc có thể là một bộ nối bus trường (*fieldbus coupler*). Trong trường hợp trạm chủ là một bộ nối bus trường, nó có nhiệm vụ chuyển đổi giao thức giữa một đoạn bus trường (ví dụ PROFIBUS-DP) với mạng AS-i. Các trạm tớ còn lại có thể là một module tích cực ghép nối với tối đa 4 bộ cảm biến hoặc cơ cấu chấp hành thông thường, hoặc chính là một cảm biến/cơ cấu chấp hành có tích hợp giao diện AS-i (trạm tớ) được nối trực tiếp hay qua một bộ chia với đường truyền.

> **[HÌNH VẼ - Hình 4.27: Nguyên tắc ghép nối thiết bị trong một hệ AS-i]**
> - **Loại hình:** Sơ đồ cấu trúc mạng.
> - **Các thành phần & nhãn chữ trong hình:**
>   - `Nguồn DC` (bên trái) nối vào cáp bus hai dây chạy ngang.
>   - `AS-i Master (PC, PLC, CNC,. ..)` (phía trên) nối vào cáp bus hai dây.
>   - `AS-i Slave` / `Bộ nối tích cực`: nối vào cáp bus, phía dưới nối dây riêng tới 4 thiết bị `S/A` (nhóm chú thích: `Cảm biến/cơ cấu chấp hành thông thường`).
>   - `Bộ chia`: nối vào cáp bus, phía dưới chia ra 4 thiết bị `S/A` (vẽ có phần giao diện AS-i).
>   - Hai thiết bị `S/A` khác nối trực tiếp vào cáp bus ở bên phải.
>   - Nhóm 6 thiết bị S/A nối qua bộ chia và nối trực tiếp được chú thích chung: `Cảm biến/cơ cấu chấp hành là AS-i Slave`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Cáp AS-i hai dây vừa truyền dữ liệu vừa cung cấp nguồn (từ Nguồn DC). Một trạm chủ duy nhất (AS-i Master) kiểm soát giao tiếp. Trạm tớ có thể là module tích cực (bộ nối tích cực) ghép nối tới tối đa 4 cảm biến/cơ cấu chấp hành thông thường, hoặc là cảm biến/cơ cấu chấp hành có tích hợp giao diện AS-i nối trực tiếp hay qua bộ chia với đường truyền. S/A = cảm biến/cơ cấu chấp hành (Sensor/Actuator).

<!-- PAGE pdf=221 book=206 -->
Chiều dài tổng cộng của cáp truyền cho phép tối đa là 100 mét. Với các khoảng cách lớn hơn, cần sử dụng các bộ lặp (*repeater*) hoặc bộ mở rộng (*extender*). Số trạm tớ tối đa trong một mạng là 31, tương ứng với tối đa 124 thiết bị (mỗi trạm tớ ghép nối được tối đa 4 thiết bị). Có nghĩa là, thực hiện truyền hai chiều sẽ cho phép một trạm chủ quản lý tối đa 124 kênh vào số và 124 kênh ra số. Tốc độ truyền được qui định là 167 kbit/s, tương đương với thời gian bit là 6 μs.

Trên *Hình 4.28* là sơ đồ một cấu hình mạng AS-i tiêu biểu, sử dụng các sản phẩm của hãng Siemens. Một bộ điều khiển khả trình S7-300 với module CP 342-2 đóng vai trò là trạm chủ. Mỗi module tích cực chứa các vi mạch Slave-ASIC có thể ghép nối với 4 cảm biến/cơ cấu chấp hành thông thường. Ngược lại, một module thụ động chỉ có vai trò là một bộ chia kênh cho các thiết bị có tích hợp vi mạch giao diện mạng.

> **[HÌNH VẼ - Hình 4.28: Ví dụ cấu hình mạng AS-i]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (hình minh họa thiết bị thực tế của Siemens).
> - **Các thành phần & nhãn chữ trong hình:**
>   - `S7-300` (bộ điều khiển khả trình) với module `AS-i Master CP 342-2`.
>   - `Module thụ động (không có Slave-ASIC)`: nối với 4 thiết bị `Chấp hành/cảm biến với Slave-ASIC`.
>   - `Module tích cực (với Slave-ASIC)`: nối với 4 thiết bị `Chấp hành/cảm biến không có Slave-ASIC`.
>   - `Nguồn AS-i` (khối nguồn nối vào cáp).
>   - `Module tích cực hoặc thụ động` nối vào cáp, có `Đường nhánh` đi xuống.
>   - `Chấp hành hoặc cảm biến ghép trực tiếp` (nối thẳng vào cáp).
>   - `Đường trục` (cáp chính chạy vòng nối các module).
>   - Chú giải: ký hiệu ô đen nhỏ `▬ Trạm tớ AS-i`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** CP 342-2 trên S7-300 làm trạm chủ, nối với đường trục AS-i. Trên đường trục có: module thụ động (chỉ là bộ chia kênh cho các chấp hành/cảm biến đã tích hợp Slave-ASIC), module tích cực (chứa Slave-ASIC, ghép nối 4 chấp hành/cảm biến thông thường), nguồn AS-i, module tích cực hoặc thụ động có đường nhánh, và chấp hành/cảm biến ghép trực tiếp vào cáp.

Về cáp truyền, AS-i qui định hai loại là cáp dẫn điện thông thường (cáp tròn) và cáp AS-i đặc biệt (cáp dẹt). Trong khi cáp tròn thông thường dễ kiếm và giá thành thấp, thì loại cáp dẹt có ưu điểm là dễ lắp đặt. Đường

<!-- PAGE pdf=222 book=207 -->
kính lõi dây phải là 1.5 mm để đáp ứng yêu cầu cung cấp dòng một chiều tối thiểu 2A (24V DC).

### 4.6.3 Cơ chế giao tiếp

AS-i hoạt động theo cơ chế giao tiếp chủ-tớ. Trong một chu kỳ bus, trạm chủ thực hiện trao đổi với mỗi trạm tớ một lần theo phương pháp hỏi tuần tự (*polling*). Trạm chủ gửi một bức điện có chiều dài 14 bit, trong đó có chứa 5 bit địa chỉ trạm tớ và 5 bit thông tin (dữ liệu đầu ra hoặc mã gọi hàm) chờ đợi trạm tớ này trả lời nội trong một khoảng thời gian được định nghĩa trước. Bức điện trả lời của các trạm tớ có chiều dài 7 bit, trong đó có 4 bit thông tin (dữ liệu đầu vào hoặc kết quả thực hiện hàm). Vì khoảng cách truyền dẫn tương đối nhỏ, trong khi tốc độ truyền cố định là 167 kbit/s nên thời gian một chu kỳ bus phụ thuộc hoàn toàn vào số lượng trạm tớ ghép nối. Tuy tốc độ truyền không lớn, nhưng thời gian một chu kỳ bus tối đa được đảm bảo không lớn hơn 5 ms (với 31 trạm tớ).

Cơ chế giao tiếp chủ-tớ của AS-i một mặt cho phép thực hiện vi mạch ghép nối cho các trạm tớ rất đơn giản, dẫn đến giá thành thực hiện thấp, mặt khác tạo ra độ linh hoạt của hệ thống. Trong trường hợp xảy ra sự cố nhất thời trên bus, trạm chủ có thể gửi lại riêng từng bức điện mà nó không nhận được trả lời, chứ không cần thiết phải chờ lặp lại cả một chu trình.

Bên cạnh các bức điện dữ liệu định kỳ, trạm chủ cũng có thể gửi kèm các thông báo khác mà không gây ảnh hưởng đáng kể tới thời gian chu kỳ bus. Trong tổng cộng 9 loại thông báo có hai loại phục vụ truyền dữ liệu và tham số, hai loại dùng để đặt địa chỉ trạm tớ, năm loại được sử dụng để nhận dạng và xác định trạng thái các trạm tớ.

### 4.6.4 Cấu trúc bức điện

Các bức điện của AS-i được xây dựng trên nguyên tắc đơn giản, giảm thiểu các thông tin bổ trợ để tăng hiệu suất sử dụng đường truyền. Thực tế, tất cả các bức điện gửi từ trạm chủ (thuật ngữ AS-i: *lời gọi*) có chiều dài cố định là 14 bit và tất cả các bức điện đáp ứng từ các trạm tớ (thuật ngữ AS-i: *trả lời*) đều có chiều dài cố định là 7 bit. Cấu trúc của chúng được minh họa trên *Hình 4.29*.

<!-- PAGE pdf=223 book=208 -->
> **[HÌNH VẼ - Hình 4.29: Cấu trúc bức điện AS-i]**
> - **Loại hình:** Khung bức điện (cấu trúc bit của lời gọi và trả lời AS-i).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Ba vùng phía trên: `Lời gọi (trạm chủ)` — `Nghe` — `Trả lời (trạm tớ)`.
>   - Lời gọi (trạm chủ), 14 bit, theo thứ tự từ trái sang phải: `0` (bit đầu), `CB` (bit điều khiển), `A4 A3 A2 A1 A0` (địa chỉ trạm tớ, 5 bit), `I4 I3 I2 I1 I0` (thông tin cho trạm tớ, 5 bit), `P` (bit chẵn lẻ), `1` (bit cuối).
>   - Khoảng `Nghe` (khoảng nghỉ trống giữa lời gọi và trả lời).
>   - Trả lời (trạm tớ), 7 bit, theo thứ tự: `0` (bit đầu), `S3 S2 S1 S0` (thông tin trả lời, 4 bit), `P` (bit chẵn lẻ), `1` (bit cuối).
>   - Dấu `...` ở hai đầu chuỗi biểu thị các bức điện tiếp diễn trước và sau.
>   - Các nhãn chú thích bên dưới: bit đầu, bit điều khiển, địa chỉ trạm tớ, thông tin cho trạm tớ, bit chẵn lẻ, bit cuối, bit đầu, thông tin trả lời, bit chẵn lẻ, bit cuối.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Trạm chủ gửi lời gọi 14 bit, sau đó là khoảng nghe, rồi trạm tớ gửi trả lời 7 bit. Mỗi bức điện bắt đầu bằng bit đầu `0` và kết thúc bằng bit cuối `1`, trước bit cuối là bit chẵn lẻ `P`.

Giữa lời gọi của trạm chủ và trả lời của trạm tớ cần một khoảng thời gian nghỉ dài từ 3-8 thời gian bit. Bit điều khiển trong phần đầu lời gọi của trạm chủ ký hiệu loại thông báo dữ liệu, tham số, địa chỉ hoặc lệnh gọi. AS-i phân biệt 9 loại lệnh gọi, như được minh họa trên *Hình 4.30*.

> **[HÌNH VẼ - Hình 4.30: Cấu trúc các lệnh gọi từ trạm chủ AS-i]**
> - **Loại hình:** Khung bức điện (bảng cấu trúc 14 bit của 9 loại lệnh gọi).
> - **Các thành phần & nhãn chữ trong hình:** 9 dòng lệnh gọi, mỗi dòng 14 ô bit (từ trái sang phải: bit đầu, bit điều khiển, 5 bit địa chỉ, 5 bit thông tin, bit chẵn lẻ P, bit cuối 1), chi tiết như bảng sau:
>
> | Lệnh gọi | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
> | Trao đổi dữ liệu | 0 | 0 | A4 | A3 | A2 | A1 | A0 | 0 | D3 | D2 | D1 | D0 | P | 1 |
> | Đặt tham số | 0 | 0 | A4 | A3 | A2 | A1 | A0 | 0 | P3 | P2 | P1 | P0 | P | 1 |
> | Đặt địa chỉ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | A4 | A3 | A2 | A1 | A0 | P | 1 |
> | Reset trạm tớ | 0 | 1 | A4 | A3 | A2 | A1 | A0 | 1 | 1 | 1 | 0 | 0 | P | 1 |
> | Xóa địa chỉ mặc định | 0 | 1 | A4 | A3 | A2 | A1 | A0 | 0 | 0 | 0 | 0 | 0 | P | 1 |
> | Đọc cấu hình vào/ra | 0 | 1 | A4 | A3 | A2 | A1 | A0 | 1 | 0 | 0 | 0 | 0 | P | 1 |
> | Đọc mã căn cước | 0 | 1 | A4 | A3 | A2 | A1 | A0 | 1 | 0 | 0 | 0 | 1 | P | 1 |
> | Đọc trạng thái | 0 | 1 | A4 | A3 | A2 | A1 | A0 | 1 | 1 | 1 | 1 | 0 | P | 1 |
> | Đọc và xóa trạng thái | 0 | 1 | A4 | A3 | A2 | A1 | A0 | 1 | 1 | 1 | 1 | 1 | P | 1 |
>
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Bit điều khiển (bit thứ 2) bằng 0 với các lệnh Trao đổi dữ liệu, Đặt tham số, Đặt địa chỉ và bằng 1 với các lệnh gọi còn lại. Lệnh Đặt địa chỉ dùng địa chỉ 00000 và mang địa chỉ mới A4–A0 trong phần thông tin. Trao đổi dữ liệu mang dữ liệu D3–D0, Đặt tham số mang tham số P3–P0; các lệnh Reset/Xóa địa chỉ/Đọc cấu hình/Đọc mã căn cước/Đọc trạng thái/Đọc và xóa trạng thái phân biệt nhau bằng mã 5 bit thông tin.

### 4.6.5 Mã hóa bit

Như trong phần 2.7 đã đề cập, trong việc lựa chọn một phương pháp mã hóa bit cần chú ý một số yếu tố liên quan tới lĩnh vực ứng dụng cụ thể như khả năng đồng tải nguồn, dải tần tín hiệu mang, thông tin đồng bộ nhịp và khả năng phối hợp kiểm lỗi. Trong khi cáp hai dây sử dụng cho AS-i có đặc tính suy giảm mạnh theo tần số tăng, cũng như độ bức xạ nhiễu trong môi trường công nghiệp cần phải giảm thiểu thì việc hạn chế dải tần của tín hiệu đóng vai trò đặc biệt quan trọng. Bên cạnh đó, do yêu

<!-- PAGE pdf=224 book=209 -->
cầu đơn giản và hiệu suất của các bức điện, nên khả năng tự đồng bộ nhịp và phối hợp phát hiện lỗi cũng cần được quan tâm.

Từ các lý do nêu trên, một phương pháp mã hóa bit mới được đưa ra - phương pháp điều chế xung xoay chiều APM (*Alternate Pulse Modulation*). APM có thể xem như sự kết hợp giữa hai phương pháp AFP (*Alternate Flanks Pulse*) và mã Manchester (xem phần 2.7). *Hình 4.31* minh họa nguyên lý làm việc của phương pháp này.

> **[HÌNH VẼ - Hình 4.31: Mã hóa đường truyền AS-i sử dụng phương pháp APM]**
> - **Loại hình:** Giản đồ xung-tín hiệu.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Nhóm `Bên gửi` gồm 3 đường tín hiệu: `Dãy bit gửi đi` (dãy bit ví dụ `0 0 1 0`), `Mã Manchester`, `Dòng phát` (biên độ dòng tối đa `60mA`, dạng xung hình thang có sườn dốc).
>   - Đường `Tín hiệu điện áp trên đường truyền` với các mức `+2V` và `-2V`, gồm các xung dương và xung âm dạng hình chuông.
>   - Nhóm `Bên nhận` gồm 3 đường: `Xung âm được phát hiện`, `Xung dương được phát hiện`, `Dãy bit được tái tạo` (dãy `0 0 1 0`).
>   - Các đường kẻ chấm dọc chia thời gian theo các khoảng bit; mũi tên trục thời gian hướng sang phải.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Dãy bit gửi đi được chuyển sang mã Manchester, từ đó tạo dòng phát (0–60 mA). Mỗi sườn lên của dòng tạo một xung điện áp âm (về phía -2V), mỗi sườn xuống của dòng tạo một xung điện áp dương (về phía +2V) trên đường truyền. Bên nhận phát hiện riêng các xung âm và xung dương (thành các xung chữ nhật ngắn) và dựa vào khoảng cách giữa chúng tái tạo lại dãy bit `0 0 1 0` giống dãy bit gửi đi.

Một dãy bit cần gửi trước hết được biến đổi sang mã Manchester, với mục đích tạo thông tin đồng bộ nhịp và trung hòa sự xuất hiện của các bit 1 và 0. Dòng điện tương ứng từ bộ phát nhờ tác dụng của các cuộn cảm trong mạch cách ly dữ liệu sẽ tạo ra mức tín hiệu điện áp như mong muốn trên đường truyền. Mỗi sườn lên của dòng tạo một xung điện áp âm và ngược lại, mỗi sườn xuống của dòng tạo một xung điện áp dương trên đường truyền. Về phía bên nhận, các xung âm và dương của tín hiệu điện áp sẽ được phát hiện. Dựa vào khoảng cách xuất hiện các xung, bộ thu có thể phân biệt các bit 1 hoặc 0 và tái tạo dãy bit nguồn.

<!-- PAGE pdf=225 book=210 -->
Do các xung điện áp được tạo ra có dạng gần giống xung hình sin, có nghĩa là dải tần của tín hiệu rất hẹp và tần số của tín hiệu tương đương với tần số nhịp bus, tác động bức xạ nhiễu ra bên ngoài được giảm thiểu. Bên cạnh đó, mẫu diễn biến đặc biệt của tín hiệu trên đường truyền một mặt giúp bên nhận có thể tái tạo nhịp và mặt khác có thể phát hiện lỗi trong một số trường hợp nhất định. Hơn thế nữa, sự thay đổi tuần tự giữa các xung âm và dương sẽ làm triệt tiêu dòng một chiều ngoài mong muốn, tạo khả năng xếp chồng dòng nuôi cung cấp cho các thiết bị. Có thể nhận thấy, phương pháp này phối hợp được các ưu điểm của mã Manchester và AFP, thỏa mãn các yêu cầu như đã bàn trên đây.

### 4.6.6 Bảo toàn dữ liệu

AS-i sử dụng các bức điện rất ngắn và yêu cầu hiệu suất sử dụng các bức điện rất cao, vì vậy không thực hiện chức năng bảo toàn dữ liệu ở lớp 2 như đa số các hệ thống bus khác. Thay vào đó, lớp 1 chịu trách nhiệm hoàn toàn trong việc kiểm tra lỗi, dựa vào bit chẵn/lẻ kết hợp với phương pháp mã hóa bit hợp lý. Trước hết, trong một chu kỳ bit (6 μs) tín hiệu trên đường truyền được bộ thu lấy mẫu 16 lần. Theo phương pháp điều chế APM mô tả ở phần trên, trong mỗi chu kỳ bit phải có một hoặc hai xung và các xung kế tiếp phải đảo chiều. Chỉ các tín hiệu có dạng này mới được công nhận và giải mã trở lại, ngược lại sẽ được coi là nhiễu và bị loại bỏ. Tiếp theo, mỗi bức điện đều có chiều dài cố định, có bit đầu, bit cuối và được ngăn cách bằng một thời gian nghỉ, vì vậy một số sai lệch nhất định trong tín hiệu cũng sẽ được phát hiện. Cuối cùng, nội dung thông tin sử dụng trong mỗi bức điện (chủ hoặc tớ) được kiểm tra bằng một bit chẵn lẻ.

Mặc dù theo lý thuyết thì khoảng cách Hamming của phương pháp bit chẵn/lẻ chỉ là 2, nhưng tỉ lệ lỗi còn lại (xác xuất một bức điện bị lỗi không phát hiện được) được đánh giá là rất thấp. Ví dụ, ngay cả khi tỉ lệ bit lỗi là 0.0012 (tức khoảng 200 lỗi/s) thì khoảng cách trung bình giữa hai lần lỗi của các bức điện trạm chủ lớn hơn 10 năm.

Mỗi bức điện bị lỗi sẽ phải gửi lại. Vì lý do các bức điện ngắn nên việc gửi lại các bức điện lỗi chỉ gây ảnh hưởng đáng kể tới thời gian chu kỳ bus khi tỉ lệ bit lỗi rất lớn. Ví dụ với 31 trạm tớ, trong trường hợp truyền không có lỗi thì trong một chu kỳ bus có 33 bức điện kể cả 2 bức điện thông báo tham số được trao đổi. Thời gian chu kỳ bus sẽ là:

<!-- PAGE pdf=226 book=211 -->
$$33 \times 25 \text{ bit} \times 6\mu s/\text{bit} = 4.95 \text{ ms}$$

Nếu xuất hiện trung bình một bức điện bị lỗi và phải gửi lại trong mỗi chu kỳ, có nghĩa là vào khoảng 200 lỗi trong một giây, thì chu kỳ bit sẽ kéo dài:

$$34 \times 25 \text{ bit} \times 6\mu s/\text{bit} = 5.1 \text{ ms}$$

Trong trường hợp mười bức điện bị lỗi phải gửi lại trong một chu kỳ, thời gian chu kỳ bus sẽ là:

$$43 \times 25 \text{ bit} \times 6\mu s/\text{bit} = 6.45 \text{ ms}$$

### 4.6.7 Ghi chú và tài liệu tham khảo

Sau khi hợp tác phát triển AS-i vào năm 1994 thành công kết thúc, việc quản lý giám sát chuẩn, chứng nhận hợp chuẩn, định nghĩa các profiles và hỗ trợ các nhà sản xuất cũng như sử dụng được chuyển sang hiệp hội *AS International Association*. Trong quá trình phát triển tiếp tục, một số hạn chế trong chuẩn AS-i cũ được xóa bỏ. Ví dụ, nhiều sản phẩm AS-i cũng cho phép truyền dữ liệu tương tự qua các bức điện ngắn, hoặc cho phép các bộ cung cấp nguồn 6-8A thay cho 2A như trước đây.

Tuy nhiên, trong việc lựa chọn hệ thống mạng truyền thông, cần chú ý nhược điểm cơ bản của AS-I là chủng loại thiết bị trên thị trường có thể nối mạng được bị hạn chế. Nếu như hệ thống cần các thiết bị cảm biến và chấp hành tương tự thông thường, thì đương nhiên phải cần thêm một hệ thống bus thứ hai.

#### Tài liệu tham khảo

[1] Werner Kriesel, O.W. Madelung (Biên tập): *AS-Interface, Das Aktuator-Sensor-Interface für die Automation*. Hanser-Verlag, München-Wien, 1994.

<!-- PAGE pdf=227 book=212 -->
## 4.7 Foundation Fieldbus

Sự xuất hiện của nhiều hệ bus trường khác nhau dẫn đến việc ra đời của hai tổ chức ISP và WorldFIP vào năm 1993, với cùng mục đích là xây dựng một chuẩn bus trường thống nhất. Trong khi ISP về cơ bản dựa trên nền tảng là PROFIBUS, WorldFIP đại diện cho giới sản xuất và sử dụng các sản phẩm FIP. Cuối năm 1994, các thành phần đại diện phía Bắc Mỹ trong hai tổ chức này đi tới thống nhất thành lập hiệp hội mang tên *Fieldbus Foundation* (FF) nhằm chấm dứt sự phân nhánh trong việc xây dựng chuẩn. Tuy nhiên, các tư tưởng đại diện trong tổ chức mới này không dựa hẳn vào PROFIBUS hay FIP, mà hướng tới một hệ bus trường mới sử dụng lớp vật lý theo IEC 1158-2. Điều này dẫn tới việc các thành phần đại diện châu Âu đã rút lui và quay trở lại với hệ thống của họ trong khuôn khổ PNO (*PROFIBUS Nutzerorganisation*) cũng như WorldFIP.

Hiện nay Fieldbus Foundation có hơn 130 công ty thành viên trên khắp thế giới, chiếm đại đa số các nhà cung cấp thiết bị đo lường và điều khiển. Hệ thống bus trường được phát triển trong khuôn khổ của FF được gọi là *Foundation Fieldbus*. Trong dự định phát triển, hệ bus này sẽ hỗ trợ 3 loại mạng với các tốc độ truyền 31,25 kbit/s, 1 Mbit/s và 2,5 Mbit/s. Tuy nhiên, cho đến nay chỉ loại mạng 31,25 kbit/s - còn gọi là H1 - mới có đầy đủ các đặc tả và được chuẩn hóa trong IEC 61158. Các phiên bản tốc độ cao hơn được thay thế bằng High-Speed Ethernet (HSE) cũng được chuẩn hóa trong IEC 61158. Tương tự như PROFIBUS-PA, phạm vi ứng dụng tiêu biểu của H1 là các ngành công nghiệp chế biến. Các công ty lớn như ABB, Fisher-Rosemount (Emerson Process Management), Honeywell, National Instruments, Endress+Hauser và Yokogawa đều có hàng loạt sản phẩm hỗ trợ. Phần trình bày trong mục này cũng chỉ đề cập tới mạng H1, mạng HSE sẽ được nói tới trong mục 4.8.

### 4.7.1 Kiến trúc giao thức

Công nghệ Foundation Fieldbus bao gồm lớp vật lý, "ngăn" truyền thông (*Communication "Stack"*) và các chương trình ứng dụng (*User Application*), trong đó ngăn truyền thông tương ứng với lớp 2 và lớp 7 theo mô hình OSI (*Hình 4.32*). Cũng như nhiều hệ bus trường khác, các lớp 3-6 không được thực hiện.

<!-- PAGE pdf=228 book=213 -->
Lớp vật lý được thực hiện dựa theo chuẩn IEC 1158-2 (nay là IEC 61158-2) và ISA S50.02-1992. Lớp liên kết dữ liệu dựa trên chuẩn IEC/ISA DLL. Lớp ứng dụng thực hiện các dịch vụ *Fieldbus Message Specification* (FMS) giống như PROFIBUS (xem 4.1.6). Lớp con FAS (*Fieldbus Access Sublayer*) có chức năng liên kết FMS với lớp liên kết dữ liệu. Các chương trình ứng dụng nằm ngoài phạm vi của mô hình OSI, được mô tả dưới dạng các khối chức năng (*Function Block*, FB) và một ngôn ngữ mô tả thiết bị (*Device Description Language*, DDL).

> **[HÌNH VẼ - Hình 4.32: Kiến trúc giao thức Foundation Fieldbus]**
> - **Loại hình:** Mô hình lớp OSI.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Hình elip trên cùng: `Chương trình ứng dụng` (nằm ngoài ngăn xếp lớp).
>   - Bảng lớp (từ trên xuống): `Lớp 7` gồm hai phần `FMS` (trên) và `FAS` (dưới); `Lớp 3-6`: `Không thể hiện`; `Lớp 2`: `Lớp liên kết dữ liệu`; `Lớp 1`: `Lớp vật lý`.
>   - Dấu ngoặc nhọn bên phải bao các phần FMS, FAS, Lớp 3-6 và Lớp 2, ghi nhãn `Ngăn truyền thông`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Foundation Fieldbus gồm lớp vật lý (lớp 1), ngăn truyền thông (lớp 2 – lớp liên kết dữ liệu, và lớp 7 – FAS + FMS; các lớp 3-6 không được thực hiện) và chương trình ứng dụng nằm phía trên, ngoài mô hình OSI. FAS nằm giữa FMS và lớp liên kết dữ liệu.

### 4.7.2 Cấu trúc mạng và kỹ thuật truyền dẫn

Hai phương tiện truyền dẫn được sử dụng trong Foundation Fieldbus là cáp điện và cáp quang. Phần trình bày dưới đây chỉ đề cập tới cấu trúc mạng và kỹ thuật truyền dẫn liên quan tới cáp điện.

Chiều dài tổng cộng tối đa cho phép trong một đoạn mạng phụ thuộc vào loại cáp truyền. Có 4 loại cáp truyền được đặt tên là A, B, C và D theo thứ tự chất lượng từ cao đến thấp. Bảng 4.9 liệt kê kích cỡ và chiều dài tổng cộng tối đa của một đoạn mạng đối với từng loại cáp. D là loại cáp trơn nhiều lõi có một vỏ bọc chống nhiễu bên ngoài, có chất lượng thấp nhất nên hầu như không được sử dụng. C là loại cáp đôi dây xoắn một hoặc nhiều lõi không có bọc lót chống nhiễu, có thể sử dụng trong một số lĩnh vực ứng dụng ít nhiễu và khoảng cách truyền ngắn. Loại B tương tự như C, nhưng có bọc lót chống nhiễu cho từng đôi dây. Loại A lượng cao nhất, chính là đôi dây xoắn STP một lõi.

<!-- PAGE pdf=229 book=214 -->
**Bảng 4.9: Các loại cáp điện Foundation Fieldbus**

| Loại cáp | Mô tả | Kích cỡ | Chiều dài tối đa |
|---|---|---|---|
| A | Đôi dây xoắn STP | #18 AWG (0,8 mm²) | 1900 m |
| B | Đôi dây xoắn nhiều lõi có bọc lót | #22 AWG (0,32 mm²) | 1200 m |
| C | Đôi dây xoắn nhiều lõi không bọc lót | #26 AWG (0,13 mm²) | 400 m |
| D | Cáp trơn nhiều lõi, một lớp bọc lót | #16 AWG (1,25 mm²) | 200 m |

Foundation Fieldbus hỗ trợ các cấu trúc mạng khác nhau như đường trục/đường nhánh, daisy-chain và hình sao (*Hình 4.33*). Trong nhiều trường hợp cũng có thể sử dụng cách ghép nối điểm-điểm, tuy nhiên cách này không mang nhiều lợi ích của một hệ bus trường.

> **[HÌNH VẼ - Hình 4.33: Các cấu trúc mạng Foundation Fieldbus]**
> - **Loại hình:** Sơ đồ cấu trúc mạng.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Máy tính trên cùng nối vào đường `Bus điều khiển/ Bus hệ thống`.
>   - Khối module `Fieldbus I/O hoặc PLC` nối xuống từ bus điều khiển/bus hệ thống, có nhiều đầu ra (đường dây) đi xuống các thiết bị trường.
>   - `Hộp chia` (hộp nhỏ nối với một đường từ Fieldbus I/O/PLC).
>   - Các thiết bị trường: biểu tượng hình tròn (thiết bị đo/cảm biến) và biểu tượng van có cơ cấu chấp hành (van điều khiển).
>   - Bốn nhóm cấu trúc ghi nhãn bên dưới: `Điểm-điểm`, `Đường trục/ đường nhánh`, `Daisy-chain`, `Hình sao`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:**
>   - `Điểm-điểm`: mỗi thiết bị (2 thiết bị tròn và 1 van) được nối bằng một đường dây riêng tới Fieldbus I/O/PLC.
>   - `Đường trục/ đường nhánh`: một đường trục từ Fieldbus I/O/PLC, các thiết bị (2 thiết bị tròn, 1 van) rẽ nhánh từ đường trục.
>   - `Daisy-chain`: một đường dây đi nối tiếp lần lượt qua từng thiết bị (thiết bị này nối tiếp sang thiết bị kế tiếp).
>   - `Hình sao`: một đường dây từ Fieldbus I/O/PLC tới hộp chia, từ hộp chia tỏa ra các đường riêng tới từng thiết bị (2 thiết bị tròn, 1 van).

Trong cấu trúc đường trục/đường nhánh, đường nhánh (được gọi là *spur*) có thể có chiều dài từ 1-120 mét, tùy theo số lượng thiết bị tham gia. Ví dụ, với số trạm từ 1-12 thì chiều dài đường nhánh có thể là 120 mét,

<!-- PAGE pdf=230 book=215 -->
nhưng với số trạm từ 25 trở lên đường nhánh chỉ được phép dài tối đa 1 mét.

Số trạm cho phép trong một đoạn mạng phụ thuộc vào các yếu tố như công suất nguồn, tiêu hao công suất ở các thiết bị và loại cáp truyền, tuy nhiên không vượt quá 32 nếu không sử dụng bộ lặp. Có thể sử dụng tối đa 4 bộ lặp, cho phép tăng khoảng cách truyền tối đa lên tổng cộng 9500 mét và nâng tổng số trạm trong toàn mạng lên 240.

Để thích hợp với các ứng dụng trong công nghiệp chế biến, đặc biệt trong môi trường dễ cháy nổ, các tín hiệu truyền được mã hóa theo phương pháp Manchester. Bit 1 ứng với sườn xuống và bit 0 ứng với sườn lên của tín hiệu ở giữa một chu kỳ bit. Bên gửi và bên nhận có thể đồng bộ nhịp cho từng bức điện dựa vào chính tín hiệu mang thông tin, vì thế chế độ truyền ở đây là đồng bộ. Một trạm phát cũng có thể lợi dụng đặc tính triệt tiêu dòng một chiều của phương pháp mã hóa bit này để cung cấp nguồn nuôi cho các thiết bị khác trên cùng đường truyền. Điện áp nguồn nuôi DC có thể từ 9-32 Volt, nhưng công suất bị hạn chế trong các ứng dụng yêu cầu an toàn cháy nổ. Với dòng đầu ra của bộ phát ±10mA, mức tín hiệu mang thông tin dao động trong phạm vi 0,75 - 1,0 V. *Hình 4.34* minh họa các mức tín hiệu trong mạng Foundation Fieldbus.

> **[HÌNH VẼ - Hình 4.34: Các tín hiệu trong mạng Foundation Fieldbus]**
> - **Loại hình:** Giản đồ xung-tín hiệu kết hợp sơ đồ mạch điện.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Đồ thị trên bên trái `Thiết bị bus trường`: trục tung `Dòng thiết bị` (gốc `0`, chiều `+`), trục hoành chia hai giai đoạn `Thu` (dòng không đổi) và `Phát` (dòng dao động dạng xung hình thang); biên độ dao động dòng `15..20 mA`.
>   - Mũi tên đậm chỉ xuống từ đồ thị dòng tới mạch điện.
>   - Sơ đồ mạch `Mạng bus trường`: khối `Nguồn` bên trái nối vào hai dây bus; hai mạch kết cuối (mỗi mạch gồm điện trở `100 Ohm` mắc nối tiếp tụ `C`, được khoanh hình elip) mắc giữa hai dây ở hai đầu; thiết bị bus trường nối vào hai dây ở giữa (hai đầu nối phía trên).
>   - Mũi tên rỗng chỉ từ mạch sang đồ thị bên phải.
>   - Đồ thị bên phải `Tín hiệu bus trường`: trục tung `Điện áp`, trục hoành `Thời gian`; mức điện áp một chiều `Nguồn 9..32 V`, trên đó xếp chồng tín hiệu dao động có biên độ `0.75..1 V`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Khi phát, thiết bị bus trường thay đổi dòng tiêu thụ (dao động 15..20 mA); dòng này đi qua các trở kết cuối 100 Ohm (nối tiếp tụ C) của mạng bus trường, tạo nên tín hiệu điện áp dao động 0.75..1 V xếp chồng trên điện áp nguồn nuôi một chiều 9..32 V.

<!-- PAGE pdf=231 book=216 -->
### 4.7.3 Cơ chế giao tiếp

Phương pháp truy nhập bus ở Foundation Fieldbus là một kết hợp giữa Master/Slave, Token Passing và TDMA. Một thiết bị với vai trò trạm chủ - được gọi là *Link Active Scheduler* (LAS) – có chức năng phân chia và kiểm soát quyền truy nhập cho toàn bộ mạng. Tuy nhiên, bộ LAS không nhất thiết tham gia vào các hoạt động giao tiếp, trao đổi dữ liệu trong mạng. Các thiết bị mạng Foundation Fieldbus được chia làm hai loại là thiết bị cơ sở (*Basic Device*) và trạm chủ liên kết (*Link Master*). Chỉ các trạm chủ liên kết mới có khả năng trở thành bộ LAS (*Link Active Scheduler*).

Lớp liên kết dữ liệu của Foundation Fieldbus qui định hai cơ chế giao tiếp là lập lịch (*scheduled communication*) và không lập lịch (*unscheduled communication*). Giao tiếp lập lịch đặc trưng cho trao đổi dữ liệu tuần hoàn, định kỳ giữa các thiết bị, trong khi giao tiếp không lập lịch được sử dụng chủ yếu trong việc truyền tham số và gửi các thông báo báo động.

*Hình 4.35* minh họa hai cơ chế giao tiếp cơ bản của Foundation Fieldbus. Trong cơ chế giao tiếp lập lịch (*Hình 4.35*a), bộ LAS lưu giữ trong một danh sách tất cả các bộ nhớ đệm chứa dữ liệu tuần hoàn của các thiết bị cũng như thời gian cần thiết để truyền các dữ liệu đó. Khi đến lượt, một trạm sẽ nhận được một thông báo *Compel Data* (CD) từ bộ LAS. Sau khi nhận được CD, nó sẽ gửi dữ liệu trong vùng nhớ đệm tới tất cả các trạm khác trong mạng. Trạm gửi đóng vai trò là *publisher*, các trạm muốn được nhận là *subscriber*. Cơ chế này tương tự như việc sử dụng một vùng nhớ chung trong một số hệ khác. Kiểu dữ liệu trao đổi ở đây thông thường là giá trị các biến quá trình sử dụng trong các mạch vòng điều khiển.

Xen giữa các hoạt động trao đổi dữ liệu mang tính chất tuần hoàn, mỗi thiết bị trên bus còn có cơ hội gửi các thông báo không lập lịch (*Hình 4.35*b). Bộ LAS quản lý tất cả các trạm tham gia vào mạng thông qua một "Danh sách sống" (*Live List*). Bộ LAS lần lượt gửi *pass token* (PT) tới từng thiết bị trong danh sách. Khi nhận được PT, một thiết bị có thể gửi thông báo đến một hoặc nhiều trạm khác. Nếu không có nhu cầu gửi nữa, thiết bị gửi trả lại token cho bộ LAS. Thời gian tối đa một trạm được giữ token do LAS hạn chế và kiểm soát. Cơ chế giao tiếp này được sử dụng trong việc gửi các bản tin cảnh báo hoặc thay đổi tham số.

<!-- PAGE pdf=232 book=217 -->
> **[HÌNH VẼ - Hình 4.35: Các cơ chế giao tiếp trong Foundation Fieldbus]**
> - **Loại hình:** Sơ đồ khối (minh họa cơ chế giao tiếp trên bus).
> - **Các thành phần & nhãn chữ trong hình:**
>   - **(a) Giao tiếp lập lịch:** khối `LAS` với danh sách `Schedule` gồm các mục `a`, `b`, ... (con trỏ chỉ vào mục `a`); một đường bus nằm ngang; ba thiết bị nối vào bus: `publisher` (chứa bộ đệm `Dữ liệu a`), `subscriber` (chứa `Dữ liệu a`), `subscriber` (chứa `Dữ liệu a`). Mũi tên nét đứt `CD(a)` từ LAS tới publisher; mũi tên nét đứt `Thông báo` từ publisher đi lên bus rồi tới hai subscriber.
>   - **(b) Giao tiếp không lập lịch:** khối `LAS` với danh sách `Live List` gồm các mục `x`, `y`, `z` (con trỏ chỉ vào `x`); ba thiết bị nối vào bus: `server x` (chứa `Dữ liệu`), `y` (không có dữ liệu gửi), `client z` (chứa `Dữ liệu`). Mũi tên nét đứt `PT(x)` từ LAS tới server x; mũi tên nét đứt `Thông báo` từ server x qua bus tới client z.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:**
>   - (a) Theo lịch (Schedule), LAS gửi Compel Data `CD(a)` tới trạm có dữ liệu a; trạm này (publisher) gửi thông báo chứa dữ liệu a lên bus, tất cả các subscriber cùng nhận và cập nhật bộ đệm Dữ liệu a.
>   - (b) LAS lần lượt gửi pass token `PT(x)` cho các trạm trong Live List; khi nhận PT, trạm x (server) gửi thông báo dữ liệu tới trạm z (client); trạm y không tham gia trao đổi trong lượt này.

### 4.7.4 Cấu trúc bức điện

Quá trình xây dựng bức điện qua từng lớp giao thức của Foundation Fieldbus được minh họa trên *Hình 4.36*. Độ dài mỗi ô trong bức điện được tính bằng byte. Dữ liệu sử dụng tối đa là 251 byte trong một bức điện. Qua mỗi lớp trong ngăn giao thức, bức điện lại được gắn thêm phần thông tin liên quan tới việc xử lý giao thức ở lớp đó. Ví dụ, phần FMS PCI mô tả kiểu đối tượng VFD và dịch vụ FMS được sử dụng, phần DLL PCI mang thông tin về cơ chế giao tiếp và kiểu liên kết. Ở lớp vật lý, khung tạo ra từ lớp liên kết dữ liệu còn được gắn thêm ô khởi đầu và các ô ngăn cách phục vụ mục đích đồng bộ hóa nhịp cũng như nhận biết đầu cuối của bức điện.

Foundation Fieldbus sử dụng phương pháp mã hóa bit Manchester lưỡng cực. Trong mỗi chu kỳ bit đều có ít nhất một xung được tạo ra, do đó mã Manchester có thể sử dụng trong việc đồng bộ nhịp. Cụ thể, việc đồng bộ hóa được thực hiện cho từng bức điện thông qua 8 bit 1 và 0 luân phiên trong ô đánh dấu mở đầu (*Preamble*). Trong trường hợp sử dụng thêm các bộ lặp thì độ dài ô mở đầu này có thể hơn 1 byte. Riêng các ô

<!-- PAGE pdf=233 book=218 -->
ngăn cách đầu (*Start Delimiter*) và ngăn cách cuối (*End Delimiter*) được mã hóa theo một sơ đồ đặc biệt, như minh họa trên *Hình 4.37*. Lưu ý rằng các tín hiệu N+ và N- không thay đổi giữa một chu kỳ bit.

> **[HÌNH VẼ - Hình 4.36: Cấu trúc bức điện trong Foundation Fieldbus]**
> - **Loại hình:** Khung bức điện (quá trình đóng gói bức điện qua các lớp giao thức).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Bên trái: elip `CHƯƠNG TRÌNH ỨNG DỤNG`; ngăn xếp lớp từ trên xuống: `FMS`, `FAS`, `LIÊN KẾT DL`, `LỚP VẬT LÝ`.
>   - Mức chương trình ứng dụng: `USER DATA`.
>   - Mức FMS: `FMS PCI` (4 byte) + `USER ENCODED DATA` (0..251 byte).
>   - Mức FAS: `FAS PCI` (1 byte) + `FMS PDU` (4..255 byte).
>   - Mức liên kết dữ liệu: `DLL PCI` (5 byte) + `FAS PDU` (5..256 byte) + `FCS` (2 byte).
>   - Mức lớp vật lý: `PREAMBLE` (1 byte, ghi chú "( > 1 khi sử dụng bộ lặp)") + `START-DELIMITER` (1 byte) + `FAS PDU` (8..273 byte, như nhãn trong hình) + `END-DELIMITER` (1 byte).
>   - Chú giải: `PCI: Protocol Control Information`; `PDU: Protocol Data Unit`; `DLL: Data Link Layer`; `FCS: Frame Check Sequence`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Đi từ trên xuống, mỗi lớp lấy toàn bộ đơn vị dữ liệu của lớp trên làm phần dữ liệu và gắn thêm phần PCI của mình ở phía trước (lớp liên kết dữ liệu gắn thêm FCS 2 byte ở cuối); ở lớp vật lý khung được gắn thêm Preamble, Start-Delimiter ở đầu và End-Delimiter ở cuối. Dữ liệu người dùng tối đa 251 byte.

> **[HÌNH VẼ - Hình 4.37: Mã hóa các ô khởi đầu và ngăn cách trong bức điện Foundation Fieldbus]**
> - **Loại hình:** Giản đồ xung-tín hiệu.
> - **Các thành phần & nhãn chữ trong hình:**
>   - `CLOCK`: xung nhịp mức `1`/`0`, 8 chu kỳ bit, các đường chấm dọc chia giữa và ranh giới chu kỳ bit.
>   - `PREAMBLE` (mức `+`, `0`, `-`): dãy bit `1 0 1 0 1 0 1 0`, mỗi bit có một sườn chuyển mức ở giữa chu kỳ bit (mũi tên xuống với bit 1, mũi tên lên với bit 0).
>   - `START DELIMITER` (mức `+`, `0`, `-`): dãy ký hiệu `1 N+ N- 1 0 N- N+ 0`.
>   - `END DELIMITER` (mức `+`, `0`, `-`): dãy ký hiệu `1 N+ N- N+ N- 1 0 1`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Bit 1 tương ứng sườn xuống, bit 0 tương ứng sườn lên ở giữa chu kỳ bit (mã Manchester lưỡng cực). Các ký hiệu đặc biệt `N+` (giữ mức + suốt chu kỳ bit) và `N-` (giữ mức - suốt chu kỳ bit) không có sườn chuyển mức giữa chu kỳ bit, nhờ đó Start Delimiter và End Delimiter được phân biệt với dữ liệu thường.

<!-- PAGE pdf=234 book=219 -->
### 4.7.5 Dịch vụ giao tiếp

#### Fieldbus Access Sublayer (FAS)

Lớp con FAS sử dụng hai cơ chế giao tiếp ở lớp 2 để cung cấp các dịch vụ cho lớp FMS. Kiểu dịch vụ FAS được mô tả bởi các quan hệ giao tiếp ảo VCR (*Virtual Communication Relationships*). Ba kiểu VCR được định nghĩa như sau:

- Kiểu *Client/Server*: Giao tiếp không lập lịch giữa một trạm gửi (*server*) và một trạm nhận (*client*), các thông báo được xếp trong hàng đợi theo thứ tự có ưu tiên. Kiểu VCR này thường được sử dụng trong việc nạp chương trình lên xuống, thay đổi các tham số điều khiển hoặc xác nhận báo cáo.
- Kiểu phân phối báo cáo (*Report Distribution*): Giao tiếp không lập lịch giữa một trạm gửi và một nhóm trạm nhận, thường được sử dụng trong việc gửi các thông báo báo động.
- Kiểu *Publisher/Subscriber*: Giao tiếp lập lịch giữa một trạm gửi (*publisher*) và nhiều trạm nhận (*subscriber*), dữ liệu được cập nhật mang tính toàn cục như nằm trong một vùng nhớ chung cho toàn bộ mạng.

#### Fieldbus Message Specification (FMS)

Các dịch vụ FMS cho phép các chương trình ứng dụng gửi thông báo cho nhau trên bus theo một chuẩn thống nhất về tập dịch vụ cũng như cấu trúc thông báo (xem chi tiết trong 4.1.6). Ngoại trừ một số dịch vụ báo cáo thông tin và sự kiện, hầu hết các dịch vụ FMS khác đều sử dụng kiểu VCR Client/Server.

Dữ liệu cần trao đổi qua bus được biểu diễn qua một "Mô tả đối tượng" (*object description*). Các mô tả đối tượng được tập hợp thành một cấu trúc gọi là danh mục đối tượng (*object dictionary*, OD). Mỗi mô tả đối tượng được phân biệt qua chỉ số trong danh mục đối tượng. Chỉ số 0 được gọi là đầu danh mục, cung cấp phần mô tả cho bản thân danh mục, cũng như định nghĩa chỉ số đầu tiên cho mô tả các đối tượng của chương trình ứng dụng. Mỗi đối tượng của chương trình ứng dụng có thể bắt đầu từ một chỉ số bất kỳ lớn hơn 255. Chỉ số 255 và các chỉ số nhỏ hơn định nghĩa các kiểu dữ liệu chuẩn, ví dụ kiểu bool, kiểu nguyên, kiểu số thực, chuỗi bít và cấu trúc dữ liệu dùng xây dựng tất cả các mô tả đối tượng khác.

<!-- PAGE pdf=235 book=220 -->
Trong FMS, mô hình thiết bị trường ảo (*Virtual Field Device*, VFD) đóng vai trò trung tâm. Một VFD là một đối tượng mang tính chất logic, được sử dụng để quan sát dữ liệu từ xa mô tả trong danh mục đối tượng. Một thiết bị thông thường có ít nhất hai VFD, như minh họa trên *Hình 4.38*.

> **[HÌNH VẼ - Hình 4.38: Các thiết bị trường ảo tiêu biểu trong Foundation Fieldbus]**
> - **Loại hình:** Sơ đồ khối (cấu trúc thiết bị trường ảo VFD trên chồng giao thức).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Hai hình elip phía trên: "Ứng dụng quản trị mạng và hệ thống" (bên trái) và "Ứng dụng khối chức năng" (bên phải).
>   - Khung nét đứt bên trái: "VFD quản trị mạng và hệ thống", chứa hai khối:
>     - Khối 1: "Mô tả đối tượng NMIB" và "Dữ liệu đối tượng NMIB".
>     - Khối 2: "Mô tả đối tượng SMIB" và "Dữ liệu đối tượng SMIB".
>   - Khung nét đứt bên phải: "VFD ứng dụng", chứa một khối: "Mô tả đối tượng FBAP" và "Dữ liệu đối tượng FBAP".
>   - Chồng giao thức ở dưới (từ trên xuống): FMS, FAS, DLL, PHY.
>   - Đường bus nằm ngang ở đáy hình, nối với lớp PHY.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Toàn bộ nằm trong một khung thiết bị. Mỗi ứng dụng (elip) nằm phía trên VFD tương ứng. Cả hai VFD (VFD quản trị mạng và hệ thống, VFD ứng dụng) đều được nối bằng các đường xuống lớp FMS; chồng giao thức FMS → FAS → DLL → PHY nối xuống đường bus. Thể hiện một thiết bị thông thường có ít nhất hai VFD: một cho quản trị mạng và hệ thống (NMIB, SMIB), một cho ứng dụng khối chức năng (FBAP).

Các dịch vụ FMS cung cấp một phương thức giao tiếp chuẩn trên bus, ví dụ thông qua các khối chức năng. Đối với mỗi kiểu đối tượng, FMS qui định một số dịch vụ riêng biệt, ví dụ đọc/ghi dữ liệu, thông báo/xác nhận sự kiện, nạp lên/nạp xuống chương trình, v.v...

### 4.7.6 Khối chức năng ứng dụng

Hiệp hội Fieldbus Foundation đã xây dựng một mô hình chương trình ứng dụng dựa trên cơ sở các khối (*block*). Một chương trình ứng dụng là một tổ chức của các khối được liên kết với nhau, trong đó mỗi khối là một đại diện cho một chức năng riêng. Có ba loại khối cơ bản là khối tài nguyên (*Resource Block*), khối chức năng (*Function Block*) và khối biến đổi (*Transducer Block*).

<!-- PAGE pdf=236 book=221 -->
#### Khối tài nguyên

Khối tài nguyên mô tả các đặc tính của thiết bị bus trường như tên thiết bị, nhà sản xuất và mã số. Trong mỗi thiết bị chỉ có một khối tài nguyên duy nhất. Một khối tài nguyên chỉ đứng một mình, không bao giờ có liên kết với các khối khác.

#### Khối chức năng

Các khối chức năng định nghĩa chức năng và đặc tính của một hệ thống điều khiển. Các tham số đầu vào và đầu ra của các khối chức năng có thể được liên kết với nhau qua bus, tạo ra cấu trúc của chương trình ứng dụng. Việc thực hiện mỗi khối chức năng được lập lịch một cách chính xác. Một chương trình ứng dụng có thể bao gồm nhiều khối chức năng. Hiệp hội FF định nghĩa một tập chuẩn các khối chức năng, trong đó các khối quan trọng nhất là:

- AI (*Analog Input*): Đại diện cho một đầu vào tương tự
- AO (*Analog Output*): Đại diện cho một đầu ra tương tự
- B (*Bias*): Biểu diễn độ dịch
- CS (*Control Selector*): Khối lựa chọn điều khiển
- DI (*Digital Input*): Đại diện cho một đầu vào số
- DO (*Digital Output*: Đại diện cho một đầu ra số
- ML (*Manual Loader*): Khối nạp bằng tay
- PD (*Proportional/Derivative*): Bộ điều chỉnh tỉ lệ/vi phân
- PID (*Proportional/Integral/Derivative*): Bộ điều chỉnh PID
- RA (*Ratio*): Khối tỉ lệ.

Tư tưởng khác biệt so với các hệ bus khác là ở đây các khối chức năng được tích hợp trong các thiết bị bus trường để cung cấp chức năng cụ thể của thiết bị. Ví dụ, một cảm biến nhiệt độ có thể chứa một khối AI, một van điều chỉnh có thể chứa một khối PID và một khối AO. Nhờ vậy, một vòng điều khiển chỉ cần sử dụng ba khối chức năng ở trong hai thiết bị này, như *Hình 4.39* mô tả.

#### Khối biến đổi

Các khối biến đổi có chức năng tách biệt các khối chức năng khỏi sự phụ thuộc vào cơ chế vào/ra vật lý cụ thể. Thông thường, mỗi khối chức năng vào/ra có một khối biến đổi tương ứng. Một khối biến đổi chứa các

<!-- PAGE pdf=237 book=222 -->
thông tin chi tiết như ngày tháng hiệu chỉnh, kiểu cảm biến hoặc cơ cấu chấp hành.

> **[HÌNH VẼ - Hình 4.39: Ví dụ các khối chức năng trong một vòng kín điều khiển]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (minh họa phân bố khối chức năng trong các thiết bị trường).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Trên cùng: một máy tính (PC, màn hình + thùng máy) nối xuống một đường bus nằm ngang cấp trên.
>   - Hai bộ điều khiển/trạm dạng rack (khối module) nối vào bus cấp trên.
>   - Từ rack bên trái đi xuống hai nhánh bus trường (bus cấp dưới): một nhánh bên trái và một nhánh bên phải.
>   - Mỗi đoạn bus trường có ba thiết bị: hai cảm biến (transmitter) và một van điều chỉnh. Nhãn khối chức năng gắn với thiết bị: cảm biến thứ nhất "AI", cảm biến thứ hai "AI", van điều chỉnh "PID" và "AO".
>   - Cả hai đoạn bus đều có cùng bố trí: AI, AI, PID + AO.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Hệ thống phân cấp: máy tính → bus cấp trên → các rack điều khiển → bus trường → thiết bị trường. Các khối chức năng được tích hợp ngay trong thiết bị trường: cảm biến chứa khối AI, van điều chỉnh chứa khối PID và khối AO; một vòng điều khiển kín chỉ cần ba khối chức năng (AI → PID → AO) trong hai thiết bị, liên kết qua bus trường.

Bên cạnh ba kiểu khối cơ bản, các đối tượng sau đây cũng được định nghĩa:

- Các khối liên kết (*Link Objects*) định nghĩa liên kết giữa các đầu vào/ra của các khối chức năng, nội bộ trong một thiết bị cũng như xuyên mạng bus trường.
- Các đối tượng ghi đồ thị (*Trend Objects*) cho phép ghi lại dữ liệu thời gian thực tại chỗ các tham số khối chức năng để có thể truy nhập từ máy chủ hoặc từ các thiết bị khác.
- Các đối tượng cảnh báo (*Alert Objects*) cho phép gửi các báo động, sự kiện trên bus.
- Các đối tượng hiển thị (*View Objects*) là các nhóm các tập tham số khối được định nghĩa trước để có thể sử dụng trên các giao diện người-máy.

Chức năng của một thiết bị được xác định bởi sự sắp xếp và liên kết giữa các khối. Các chức năng này được mô tả ra bên ngoài thông qua thiết bị trường ảo VFD, như đã nói trên đây. Đầu của một danh mục đối tượng ứng dụng chỉ tới một mục "Directory", tức mục đầu tiên trong ứng dụng các khối chức năng, như được minh họa trên *Hình 4.40*.

<!-- PAGE pdf=238 book=223 -->
> **[HÌNH VẼ - Hình 4.40: Mô tả các khối chức năng ứng dụng]**
> - **Loại hình:** Sơ đồ khối (ánh xạ ứng dụng khối chức năng vào danh mục mô tả đối tượng và thiết bị trường ảo).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Khung nét đứt lớn bên trái, tiêu đề "Function Block Application", chứa một hộp gồm các khối: "Resource Block", "Transducer Block 1" nối với "Function Block 1", "Function Block 1" nối với "View Lists"; "Links"; "Alerts"; "Transducer Block 2" nối với "Function Block 2" và "Trend Object"; "Function Block 2" nối với "View Lists".
>   - Một mũi tên cong từ hộp ứng dụng chỉ sang bảng "Object Descriptions".
>   - Bảng "Object Descriptions" gồm hai cột "Index" và nội dung:
>     - 0: OD Header
>     - (ô trống)
>     - 301: Directory
>     - 302: Resource Block
>     - 310: Transducer Block
>     - 350: Link Objects
>     - 400: Trend Objects
>     - 500: Function Block
>     - 600: Function Block
>     - 1000: View Object
>     - 2000: View Object
>     - (ô trống cuối bảng)
>   - Bên phải: một mũi tên cong từ khung "Function Block Application" chỉ tới đám mây nét đứt "User Application Virtual Field Device"; bên dưới là khối "Stack", rồi khối "Physical Layer", nối xuống đường "Fieldbus".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Các khối của ứng dụng (khối tài nguyên, khối biến đổi, khối chức năng, liên kết, cảnh báo, đối tượng ghi đồ thị, danh sách hiển thị) được mô tả trong danh mục đối tượng (Object Descriptions) theo chỉ số (Index); đầu danh mục là OD Header (index 0), mục đầu tiên của ứng dụng là "Directory" (index 301). Toàn bộ ứng dụng khối chức năng được biểu diễn ra bên ngoài như một thiết bị trường ảo ứng dụng người sử dụng (User Application Virtual Field Device), nằm trên Stack và Physical Layer, nối với Fieldbus.

### 4.7.7 Ghi chú và tài liệu tham khảo

Các hệ sử dụng Foundation Fieldbus hiện nay chưa có mặt nhiều trong các ứng dụng công nghiệp ngoài phạm vi Bắc Mỹ, bởi giới công nghiệp ở châu Âu có xu hướng theo PROFIBUS-PA. Tuy nhiên, ngày càng có nhiều nhà sản xuất quan tâm và tung ra các sản phẩm hỗ trợ các ứng dụng điều khiển quá trình, đặc biệt là cho môi trường yêu cầu an toàn cháy nổ.

#### Tài liệu tham khảo

[1] Fieldbus Foundation: *Foundation Fieldbus Specifications*, Rev. 1.3, 1998.

[2] Fieldbus Foundation: *Foundation Fieldbus Technical Overview*. Tài liệu FD-043, Rev. 2.0, 1998.

[3] Fieldbus Foundation: *Foundation Fieldbus Application Guide – 31,25 kbit/s Wiring and Installation*. Tài liệu AG-140, Rev. 1.0, 1996.

[4] Jonas Berge: *Fieldbuses for Process Control: Engineering, Operation and Maintenance*. ISA, 2002.

<!-- PAGE pdf=239 book=224 -->
## 4.8 Ethernet

Ethernet là kiểu mạng cục bộ (LAN) được sử dụng rộng rãi nhất hiện nay. Thực chất, Ethernet chỉ là mạng cấp dưới (lớp vật lý và một phần lớp liên kết dữ liệu), vì vậy có thể sử dụng các giao thức khác nhau ở phía trên, trong đó TCP/IP là tập giao thức được sử dụng phổ biến nhất. Tuy vậy, mỗi nhà cung cấp sản phẩm có thể thực hiện giao thức riêng hoặc theo một chuẩn quốc tế cho giải pháp của mình trên cơ sở Ethernet. *High Speed Ethernet* (HSE) của Fieldbus Foundation chính là một trong tám hệ bus trường được chuẩn hóa quốc tế theo IEC 61158.

Ethernet có xuất xứ là tên gọi một sản phẩm của công ty Xerox, được sử dụng đầu tiên vào năm 1975 để nối mạng 100 trạm máy tính với cáp đồng trục dài 1km, tốc độ truyền 2,94 Mbit/s và áp dụng phương pháp truy nhập bus CSMA/CD. Từ sự thành công của sản phẩm này, Xerox đã cùng DEC và Intel đã xây dựng một chuẩn 10 Mbit/s-Ethernet. Chuẩn này chính là cơ sở cho IEEE 802.3 sau này. Đặc biệt, với phiên bản 100 Mbit/s (Fast Ethernet, IEEE 802.3u), Ethernet ngày càng đóng một vai trò quan trọng trong các hệ thống công nghiệp. Bên cạnh việc sử dụng cáp đồng trục, đôi dây xoắn và cáp quang, gần đây Ethernet không dây (*Wireless LAN*, IEEE 802.11) cũng đang thu hút sự quan tâm lớn.

### 4.8.1 Kiến trúc giao thức

*Hình 4.41* minh họa kiến trúc giao thức của Ethernet/IEEE 802.3 trong tập chuẩn IEEE 802. Lớp liên kết dữ liệu được chia thành 2 lớp con là lớp LLC (*Logical Link Control*) và MAC (*Medium Access Control*). Như vậy, phạm vi của Ethernet/IEEE 802.3 chỉ bao gồm lớp vật lý và lớp MAC.

> **[HÌNH VẼ - Hình 4.41: Ethernet/IEEE 802.3 trong tập chuẩn IEEE 802]**
> - **Loại hình:** Mô hình lớp OSI (sơ đồ phân lớp của tập chuẩn IEEE 802).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Nhãn các lớp bên trái (từ trên xuống): "2b LLC", "2a MAC", "1 Vật lý".
>   - Lớp 2b LLC: một ô duy nhất trải ngang toàn bộ: "802.2".
>   - Lớp 2a MAC + 1 Vật lý: các cột dọc chuẩn riêng: "802.1", "802.3" (với phần MAC ghi "CSMA/CD"), "• • •" (các chuẩn khác), "802.14".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** LLC (802.2) là lớp con chung cho tất cả các chuẩn; bên dưới, mỗi chuẩn (802.1, 802.3, …, 802.14) định nghĩa riêng lớp MAC và lớp vật lý. Ethernet/IEEE 802.3 sử dụng phương pháp truy nhập CSMA/CD ở lớp MAC, phạm vi của nó chỉ bao gồm lớp vật lý và lớp MAC.

Điểm khác biệt cơ bản so với đặc tả Ethernet lúc đầu là chuẩn 802.3 đã đưa ra một họ các hệ thống mạng trên cơ sở CSMA/CD, với tốc độ truyền

<!-- PAGE pdf=240 book=225 -->
từ 1-10 Mbit/s cho nhiều môi trường truyền dẫn khác nhau. Bên cạnh đó, trong cấu trúc bức điện cũng có sự khác biệt nhỏ: ô chứa chiều dài bức điện theo 802.3 chỉ định kiểu giao thức phía trên ở Ethernet (xem mục *Mã hóa bit và cấu trúc bức điện*). Tuy nhiên, ngày nay khi ta nói tới Ethernet cũng là chỉ một loại sản phẩm thực hiện theo chuẩn IEEE 802.3.

### 4.8.2 Cấu trúc mạng và kỹ thuật truyền dẫn

Về mặt logic, Ethernet có cấu trúc bus. Cấu trúc mạng vật lý có thể là đường thẳng hoặc hình sao tùy theo phương tiện truyền dẫn. Bốn loại cáp thông dụng nhất cùng các đặc tính được liệt kê trong bảng 4.10. Các tên hiệu 10BASE5, 10BASE2, 10BASE-T và 10BASE-F được sử dụng với ý nghĩa như sau:

> **[HÌNH VẼ - Sơ đồ giải thích ký hiệu 10BASE5 (không đánh số hình)]**
> - **Loại hình:** Sơ đồ chú giải ký hiệu tên cáp Ethernet.
> - **Các thành phần & nhãn chữ trong hình:** Ký hiệu "10BASE5" ở giữa, với ba chú thích:
>   - Phần "10" → "Tốc độ truyền (Mbit/s)".
>   - Phần "BASE" → "Truyền dải cơ sở (baseband)".
>   - Phần "5" → "Khoảng cách truyền (100m) với cáp đồng trục / T cho đôi dây xoắn, F cho cáp quang".
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Tên hiệu gồm: tốc độ truyền tính bằng Mbit/s + phương pháp truyền dải cơ sở + chữ số chỉ khoảng cách truyền tính theo đơn vị 100 m (với cáp đồng trục), hoặc chữ T (đôi dây xoắn), F (cáp quang).

Loại 10BASE5 còn được gọi là cáp dầy (*thick Ethernet*), loại cáp đồng trục thường có màu vàng theo đề nghị trong 802.3. Ký kiệu 10BASE5 có nghĩa là tốc độ truyền tối đa 10 Mbit/s, phương pháp truyền tải dải cơ sở và chiều dài một đoạn mạng tối đa 500 mét. Loại cáp đồng trục thứ hai có ký hiệu 10BASE2 được gọi là cáp mỏng (*thin Ethernet*), rẻ hơn nhưng hạn chế một đoạn mạng ở phạm vi 200 mét và số lượng 30 trạm.

**Bảng 4.10: Một số loại cáp truyền Ethernet thông dụng**

| Tên hiệu | Loại cáp | Chiều dài đoạn tối đa | Số trạm tối đa/đoạn |
|---|---|---|---|
| 10BASE5 | Cáp đồng trục dầy | 500 m | 100 |
| 10BASE2 | Cáp đồng trục mỏng | 200 m | 30 |
| 10BASE-T | Đôi dây xoắn | 100 m | 1024 |
| 10BASE-F | Cáp quang | 2000 m | 1024 |

Ba kiểu nối dây với cáp đồng trục và đôi dây xoắn được minh họa trên *Hình 4.42*. Với 10BASE5, bộ nối được gọi là vòi hút (*vampire tap*), đóng vai trò một bộ thu phát (*transceiver*). Bộ thu phát chứa vi mạch điện tử thực hiện chức năng nghe ngóng đường truyền và nhận biết xung đột. Trong trường hợp xung đột được phát hiện, bộ thu phát gửi một tín hiệu không hợp lệ để tất cả các bộ thu phát khác cũng được biết rằng xung đột

<!-- PAGE pdf=241 book=226 -->
đã xảy ra. Như vậy, chức năng của module giao diện mạng được giảm nhẹ. Cáp nối giữa bộ thu phát và card giao diện mạng được gọi là cáp thu phát, có thể dài tới 50 mét và chứa tới năm đôi dây xoắn bọc lót riêng biệt (STP). Hai đôi dây cần cho trao đổi dữ liệu, hai đôi cho truyền tín hiệu điều khiển, còn đôi dây thứ năm có thể sử dụng để cung cấp nguồn cho bộ thu phát. Một số bộ thu phát cho phép nối tới tám trạm qua các cổng khác nhau, nhờ vậy tiết kiệm được số lượng bộ nối cũng như công lắp đặt.

> **[HÌNH VẼ - Hình 4.42: Ba kiểu mạng Ethernet với cáp đồng trục và đôi dây xoắn]**
> - **Loại hình:** Sơ đồ cấu trúc nối dây (ba hình con minh họa cách nối máy tính vào mạng).
> - **Các thành phần & nhãn chữ trong hình:**
>   - (a) 10BASE5: máy tính nối qua "Cáp thu phát" xuống "Bộ thu phát" gắn trên cáp đồng trục dầy; nhãn "Tap" (điểm kim xuyên vào cáp — vòi hút), "Lõi" (lõi cáp đồng trục), "Bộ thu phát".
>   - (b) 10BASE2: máy tính nối trực tiếp xuống cáp đồng trục mỏng qua "Bộ nối" hình chữ T (BNC).
>   - (c) 10BASE-T: máy tính nối bằng "Đôi dây xoắn" tới "Hub" (bộ chia); hub có nhiều cổng, mỗi cổng nối một đôi dây xoắn.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** (a) và (b) là cấu trúc bus trên cáp đồng trục: ở 10BASE5 bộ thu phát nằm ngoài, gắn vào cáp qua vòi hút và nối với máy tính qua cáp thu phát; ở 10BASE2 bộ thu phát tích hợp trong card mạng, nối với cáp qua bộ nối T. (c) là cấu trúc hình sao: mỗi trạm nối riêng với hub qua đôi dây xoắn.

Với 10BASE2, card giao diện mạng được nối với cáp đồng trục thông qua bộ nối thụ động BNC hình chữ T. Bộ thu phát được tích hợp trong bảng mạch điện tử của module giao diện mạng bên trong máy tính. Như vậy, mỗi trạm có một bộ thu phát riêng biệt.

Về bản chất, cả hai kiểu dây với cáp đồng trục như nói trên đều thực hiện cấu trúc bus (vật lý cũng như logic), vì thế có ưu điểm là tiết kiệm dây dẫn. Tuy nhiên, các lỗi phần cứng như đứt cáp, lỏng bộ nối rất khó phát hiện trực tuyến. Mặc dù đã có một số biện pháp khắc phục, phương pháp tin cậy hơn là sử dụng cấu trúc hình sao với một bộ chia (*hub*) hoặc một bộ chuyển mạch (*switch*, xem 3.5). Cấu trúc này thông thường được áp dụng với đôi dây xoắn, nhưng cũng có thể áp dụng được với cáp đồng trục (ví dụ Industrial Ethernet).

Với 10BASE-T, các trạm được nối với nhau qua một bộ chia giống như cách nối các máy điện thoại. Trong cấu trúc này, việc bổ sung hoặc tách một trạm ra khỏi mạng cũng như việc phát hiện lỗi cáp truyền rất đơn giản. Bên cạnh nhược điểm là tốn dây dẫn và công đi dây thì chi phí cho bộ chia chất lượng cao cũng là một vấn đề. Bên cạnh đó, khoảng cách tối

<!-- PAGE pdf=242 book=227 -->
đa cho phép từ một trạm tới bộ chia thường bị hạn chế trong vòng 100-150 mét.

Bên cạnh cáp đồng trục và đôi dây xoắn thì cáp quang cũng được sử dụng nhiều trong Ethernet, trong đó đặc biệt phổ biến là 10BASE-F. Với cách ghép nối duy nhất là điểm-điểm, cấu trúc mạng có thể là daisy-chain, hình sao hoặc hình cây. Thông thường, chi phí cho các bộ nối và chặn đầu cuối rất lớn nhưng khả năng kháng nhiễu tốt và tốc độ truyền cao là các yếu tố quyết định trong nhiều phạm vi ứng dụng.

Trong nhiều trường hợp, ta có thể sử dụng phối hợp nhiều loại trong một mạng Ethernet. Ví dụ, cáp quang hoặc cáp đồng trục dầy có thể sử dụng là đường trục chính hay xương sống (*backbone*) trong cấu trúc cây, với các đường nhánh là cáp mỏng hoặc đôi dây xoắn. Đối với mạng qui mô lớn, có thể sử dụng các bộ lặp. Một hệ thống không hạn chế số lượng các đoạn mạng cũng như số lượng các bộ lặp, nhưng đường dẫn giữa hai bộ thu phát không được phép dài quá 2,5km cũng như không được đi qua quá bốn bộ lặp.

Toàn bộ các hệ thống theo chuẩn 802.3 sử dụng chế độ truyền đồng bộ với mã Manchester (xem 2.7). Bit 0 tương ứng với sườn lên và bit 1 ứng với sườn xuống của xung ở giữa một chu kỳ bit. Mức tín hiệu đối với môi trường cáp điện là +0,85V và –0,85V, tạo mức trung hòa là 0V.

### 4.8.3 Cơ chế giao tiếp

Sự phổ biến của Ethernet có được là nhờ tính năng mở. Thứ nhất, Ethernet chỉ qui định lớp vật lý và lớp MAC, cho phép các hệ thống khác nhau tùy ý thực hiện các giao thức và dịch vụ phía trên. Thứ hai, phương pháp truy nhập bus ngẫu nhiên CSMA/CD (xem 2.5) không yêu cầu các trạm tham gia phải biết cấu hình mạng, vì vậy có thể bổ sung hay tách một trạm ra khỏi mạng mà không ảnh hưởng tới phần mạng còn lại. Thứ ba, việc chuẩn hóa sớm trong IEEE 802.3 giúp cho các nhà cung cấp sản phẩm thực hiện dễ dàng hơn.

Trong một mạng Ethernet, không kể tới bộ chia hoặc bộ chuyển mạch thì tất cả các trạm đều có vai trò bình đẳng như nhau. Mỗi trạm (hay nói cách khác là mỗi module giao diện mạng, mỗi card mạng) có một địa chỉ Ethernet riêng biệt, thống nhất toàn cầu. Việc giao tiếp giữa các trạm được thực hiện thông qua các giao thức phía trên, ví dụ NetBUI, IPX/SPX hoặc TCP/IP. Tùy theo giao thức cụ thể, căn cước (tên, mã số hoặc địa chỉ) của

<!-- PAGE pdf=243 book=228 -->
bên gửi và bên nhận trong một bức điện của lớp phía trên (ví dụ lớp mạng) sẽ được dịch sang địa chỉ Ethernet trước khi được chuyển xuống lớp MAC.

Bên cạnh cơ chế giao tiếp tay đôi, Ethernet còn hỗ trợ phương pháp gửi thông báo đồng loạt (*multicast* và *broadcast*). Một thông báo *multicast* gửi tới một nhóm các trạm, trong khi một thông báo *broadcast* gửi tới tất cả các trạm. Các loại thông báo này được phân biệt bởi kiểu địa chỉ, như được trình bày trong mục sau.

### 4.8.4 Cấu trúc bức điện

IEEE 802.3/Ethernet chỉ qui định lớp MAC và lớp vật lý, vì vậy một bức điện còn được gọi là *khung MAC*. Cấu trúc một khung MAC được minh họa trên *Hình 4.43*.

> **[HÌNH VẼ - Hình 4.43: Cấu trúc khung MAC theo IEEE 802.3/Ethernet]**
> - **Loại hình:** Khung bức điện.
> - **Các thành phần & nhãn chữ trong hình (từ trái sang phải, kèm độ dài):**
>
> | Ô | Mở đầu (555..5H) | SFD (D5H) | Địa chỉ đích | Địa chỉ nguồn | Độ dài/Kiểu gói | Dữ liệu | PAD | FCS |
> |---|---|---|---|---|---|---|---|---|
> | Độ dài | 7 byte | 1 byte | 2/6 byte | 2/6 byte | 2 byte | 46-1500 byte (Dữ liệu + PAD) | (chung với Dữ liệu) | 4 byte |
>
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Khung bắt đầu bằng 7 byte mở đầu giá trị 55H (bit 0/1 luân phiên) để đồng bộ nhịp, tiếp theo là byte SFD giá trị D5H đánh dấu khởi đầu khung; sau đó địa chỉ đích, địa chỉ nguồn (mỗi địa chỉ 2 hoặc 6 byte), ô độ dài/kiểu gói (2 byte), phần dữ liệu cùng ô PAD (tổng 46-1500 byte), cuối cùng là ô FCS (4 byte) kiểm lỗi.

Mở đầu một khung MAC là 56 bit 0 và 1 luân phiên, tức 7 byte giống nhau có giá trị 55H. Với mã Manchester, tín hiệu tương ứng sẽ có dạng tuần hoàn, được bên nhận sử dụng để đồng bộ nhịp với bên gửi. Như vậy, việc đồng bộ hóa chỉ được thực hiện một lần cho cả bức điện. Ở tốc độ truyền 10 Mbit/s, khoảng thời gian đồng bộ hóa là 5,6μs. Tiếp sau là một byte SFD (*Start of Frame Delimiter*) chứa dãy bit 10101011, đánh dấu khởi đầu khung MAC. Đúng ra, dãy bít mở đầu và byte SFD không thực sự thuộc vào khung MAC.

Theo 802.3, địa chỉ đích và địa chỉ nguồn có thể là 2 hoặc 6 byte, nhưng chuẩn qui định cho truyền dải cơ sở 10 Mbit/s (tức 10BASEx) chỉ sử dụng địa chỉ 6 byte. Bit cao nhất trong địa chỉ đích có giá trị 0 cho các địa chỉ thông thường và giá trị 1 cho các địa chỉ nhóm. Đối với các thông báo gửi cho tất cả các trạm (*broadcast*), tất cả các bit trong địa chỉ đích sẽ là 1.

Có hai loại địa chỉ Ethernet là các địa chỉ cục bộ và các địa chỉ toàn cầu, được phân biệt bởi bit 46 (bit gần cao nhất). Các địa chỉ cục bộ có thể đổ cứng hoặc đặt bằng phần mềm và không có ý nghĩa ngoài mạng cục bộ. Ngược lại, một địa chỉ toàn cầu được IEEE cấp phát, luôn được đổ cứng

<!-- PAGE pdf=244 book=229 -->
trong vi mạch để đảm bảo sự thống nhất trên toàn thế giới. Với 46 bit, có thể có tổng cộng $7 \cdot 10^{13}$ địa chỉ toàn cầu, cũng như $7 \cdot 10^{13}$ địa chỉ cục bộ. Tuy nhiên, số lượng các trạm cho phép trong một hệ thống mạng công nghiệp còn phụ thuộc vào kiểu cáp truyền, giao thức phía trên cũng như đặc tính của các thiết bị tham gia mạng.

Một sự khác nhau giữa Ethernet và IEEE 802.3 là ý nghĩa ô tiếp sau phần địa chỉ. Theo đặc tả Ethernet, hai byte này chứa mã giao thức chuyển gói phía trên. Cụ thể, mã 0800H chỉ giao thức IP (*Internet Protocol*) và 0806H chỉ giao thức ARP (*Address Resolution Protocol*). Theo 802.3, ô này chứa số byte dữ liệu (từ 0 tới 1500). Với điều kiện ràng buộc giữa tốc độ truyền $v$ (tính bằng bit/s), chiều dài bức điện $n$ và khoảng cách truyền $l$ (tính bằng mét) của phương pháp CSMA/CD (xem 2.5.5)

$$lv < 100.000.000n,$$

để đảm bảo tốc độ truyền 10 Mbit/s và khoảng cách 2.500m thì một bức điện phải dài hơn 250 bit hay 32 byte. Xét tới cả thời gian trễ qua bốn bộ lặp, chuẩn 802.3 qui định chiều dài khung tối thiểu là 64 byte (51,2μs), không kể phần mở đầu và byte SFD. Như vậy, ô dữ liệu phải có chiều dài tối thiểu là 46 byte. Trong trường hợp dữ liệu thực ngắn hơn 46 byte, ô PAD (*padding*) được sử dụng để lấp đầy.

Ô cuối cùng trong khung MAC chứa mã CRC 32 bit với đa thức phát

$$G(x) = x^{32}+x^{26}+x^{23}+x^{22}+x^{16}+x^{12}+x^{11}+x^{10}+x^{8}+x^{7}+x^{5}+x^{4}+x^{2}+x+1$$

Phần thông tin được kiểm soát lỗi bao gồm các ô địa chỉ, ô chiều dài và ô dữ liệu.

### 4.8.5 Truy nhập bus

Một vấn đề lớn thường gây lo ngại trong việc sử dụng Ethernet ở cấp trường là phương pháp truy nhập bus ngẫu nhiên CSMA/CD và sự ảnh hưởng tới hiệu suất cũng như tính năng thời gian thực của hệ thống. Ở đây, một trong những yếu tố quyết định tới hiệu suất của hệ thống là thuật toán tính thời gian chờ truy nhập lại cho các trạm trong trường hợp xảy ra xung đột.

Thời gian lan truyền tín hiệu một lần qua lại đường truyền được gọi là khe thời gian. Giá trị này được tính cho tối đa 2,5km đường truyền và bốn bộ lặp là 512 thời gian bit hay 51,2 μs. Sau lần xảy ra xung đột đầu tiên, mỗi trạm sẽ chọn ngẫu nhiên 0 hoặc 1 lần khe thời gian chờ trước khi thử

<!-- PAGE pdf=245 book=230 -->
gửi lại. Nếu hai trạm ngẫu nhiên cùng chọn một khoảng thời gian, hoặc có sự xung đột mới với một trạm thứ ba, thì số khe thời gian lựa chọn chờ sẽ là 0, 1, 2 hoặc 3. Sau lần xung đột thứ $i$, số khe thời gian chọn ngẫu nhiên nằm trong khoảng từ 0 tới $2^i - 1$. Tuy nhiên, sau mười lần xung đột, số khe thời gian chờ tối đa sẽ được giữ lại ở con số 1023. Sau 16 lần xung đột liên tiếp, các trạm sẽ coi là lỗi hệ thống và báo trở lại lớp giao thức phía trên. Thuật toán nổi tiếng này được gọi là *Binary Exponential Backoff* (BEB).

### 4.8.6 Hiệu suất đường truyền và tính năng thời gian thực

Với giả thiết tải tương đối lớn và không thay đổi, hiệu suất đường truyền tối ưu trong mạng Ethernet được xác định theo công thức ([1])

$$\textit{Hiệu suất tối ưu} = \frac{1}{1 + 2evl/cn},$$

với $e$ là giá trị tối ưu cho số khe thời gian tranh chấp trên một khung, $v$ là tốc độ truyền, $l$ là chiều dài dây dẫn, $c$ là tốc độ lan truyền tín hiệu và $n$ là chiều dài trung bình của một khung tính bằng bit. Hiệu suất tối ưu là một giá trị lý tưởng, chỉ đạt được khi đường truyền được sử dụng liên tục và hầu như không có xung đột trên đường truyền. Khi số lượng trạm tăng lên, nếu không có sự điều khiển ở lớp giao thức phía trên thì hiệu suất sẽ giảm đi đáng kể. Trên *Hình 4.44* là đồ thị mô tả quan hệ giữa hiệu suất đường truyền và số lượng trung bình các trạm đồng thời chờ gửi thông tin. Lưu ý, số trạm ghi trên trục hoành không phải là số trạm trong mạng. Hiệu suất thực tế rất khó có thể xác định một cách chính xác cho một cấu hình mạng.

Như vậy, việc tăng tốc độ hoặc khoảng cách truyền đều dẫn tới giảm giá trị hiệu suất tối ưu. Nhưng điều đó không có nghĩa là tăng tốc độ truyền sẽ ảnh hưởng xấu tới tính năng thời gian thực của hệ thống. Lưu ý sự khác nhau giữa hiệu suất sử dụng đường truyền (tối ưu) và tính năng thời gian thực của hệ thống. Mặc dù phương pháp truy nhập bus là ngẫu nhiên, tính năng thời gian thực có thể cải thiện rất nhiều nếu cơ chế giao tiếp của các lớp trên được thiết kế hợp lý. Cụ thể, thông qua cơ chế giao tiếp phía trên các ta có thể bổ sung biện pháp kiểm soát truy nhập và tránh được xung đột. Ví dụ, trong một mạng cấp thấp có thể thực hiện cơ chế giao tiếp chủ/tớ và hỏi tuần tự. Nếu chỉ có một trạm chủ thì việc xảy ra xung đột sẽ không xảy ra, trừ trường hợp có các thông báo đột xuất. Nếu số lượng trạm

<!-- PAGE pdf=246 book=231 -->
chủ là 2, ta có thể tính xác suất trường hợp các trạm phải thử nhiều lần sau khi xảy ra xung đột. Theo thuật toán BEB, xác suất hai trạm xung đột tới lần thứ 2 là 0,5, lần thứ 3 là 0,5/4 = 0,125, lần thứ 4 là 0,125/8 = 0,015625,... Tổng quát, khi đã xảy ra xung đột thì xác suất hai trạm lại xung đột tới lần thứ $i$ ($i > 2$) là $p(i) = p(i-1)/2^{i-1}$. Có thể thấy, khi số lượng trạm có thể cùng xung đột nhiều hơn 2 thì việc tính toán sẽ trở nên phức tạp hơn rất nhiều.

> **[HÌNH VẼ - Hình 4.44: Hiệu suất đường truyền Ethernet 10 Mbit/s]**
> - **Loại hình:** Đồ thị (đường cong hiệu suất).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Trục tung: "Hiệu suất đường truyền", thang từ 0,0 đến 1,0 (bước 0,1).
>   - Trục hoành: "Số trạm đồng thời muốn gửi", các mốc 1, 2, 4, 8, 16, 128, 256.
>   - Năm đường cong, ghi nhãn ở bên phải (từ trên xuống): "khung 1024 byte", "khung 512 byte", "khung 256 byte", "khung 128 byte", "khung 64 byte".
>   - Giá trị gần đúng đọc từ đồ thị (bắt đầu tại 1 trạm → tiệm cận khi nhiều trạm): khung 1024 byte ≈ 0,95 → ≈ 0,83; khung 512 byte ≈ 0,9 → ≈ 0,68; khung 256 byte ≈ 0,8 → ≈ 0,52; khung 128 byte ≈ 0,65 → ≈ 0,37; khung 64 byte ≈ 0,5 → ≈ 0,24.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Hiệu suất đường truyền giảm khi số trạm đồng thời muốn gửi tăng lên, giảm nhanh ở vùng ít trạm rồi tiệm cận một giá trị gần như không đổi. Khung càng dài thì hiệu suất càng cao (khung 1024 byte cao nhất, khung 64 byte thấp nhất).

Bên cạnh vấn đề bất định trong truy nhập bus, cần phải xét tới độ tin cậy của mạng Ethernet. Mặc dù Ethernet có khả năng phát hiện lỗi xung đột và các lỗi khung, các trạm không hề có xác nhận về trạng thái các bức điện nhận được. Như vậy, việc trao đổi thông tin một cách tin cậy nhất thiết phải nhờ vào một giao thức thích hợp phía trên. Trong các hệ thống mạng cục bộ văn phòng cũng như các mạng công nghiệp dựa trên Ethernet, tập giao thức TCP/IP được sử dụng rộng rãi nhất. Thông qua các cơ chế xác nhận thông báo, gửi lại dữ liệu và kiểm soát luồng giao thông, độ tin cậy cũng như tính năng thời gian thực của hệ thống được cải thiện đáng kể.

### 4.8.7 Mạng LAN 802.3 chuyển mạch

Khi số trạm tham gia tăng lên nhiều, hoạt động giao tiếp trong mạng sẽ bị tắc ngẽn một mặt do tốc độ truyền hạn chế, mặt khác cơ chế truy nhập bus không còn đảm bảo được hiệu suất như trong điều kiện bình thường.

<!-- PAGE pdf=247 book=232 -->
Để khắc phục ta có thể sử dụng mạng Ethernet tốc độ cao hoặc/và sử dụng cơ chế chuyển mạch. Mạng LAN 802.3 chuyển mạch được xây dựng trên cơ sở 10BASE-T với tốc độ truyền 10 Mbit/s thông thường. Mục đích của việc sử dụng các bộ chuyển mạch là để phân vùng xung đột và vì thế hạn chế xung đột.

> **[HÌNH VẼ - Hình 4.45: Sử dụng bộ lặp trong mạng LAN 802.3 chuyển mạch]**
> - **Loại hình:** Sơ đồ cấu trúc mạng.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Khối "SWITCH" (bộ chuyển mạch) gồm 4 module (4 cột), mỗi module có 4 cổng (vòng tròn nhỏ), tổng cộng 16 cổng.
>   - Các đường dây nối ra từ cổng ở phía trái (4 đường) và phía phải (4 đường) của switch tới các trạm; các cổng ở hai module giữa được vẽ nối lên/xuống.
>   - Khối "HUB" (bộ chia) ở bên phải, nối với một cổng của switch bằng một đường dây; HUB có nhiều đường nối ra (3 phía trên, 3 phía dưới, 3 phía phải) tới các trạm.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Các trạm có thể nối trực tiếp vào một cổng của bộ chuyển mạch, hoặc nối gián tiếp qua một bộ chia (HUB) nối vào một cổng của switch. Bộ chuyển mạch phân vùng xung đột theo module hoặc theo cổng, nhờ đó hạn chế xung đột.

*Hình 4.45* minh họa cấu trúc ghép nối mạng LAN 802.3 với một bộ chuyển mạch (*switch*, xem 3.4). Một bộ chuyển mạch tốc độ cao thường gồm 4 đến 32 module, mỗi module có 1 đến 8 cổng nối. Các trạm có thể nối trực tiếp vào một cổng của bộ chuyển mạch, hoặc qua một bộ chia.

Có hai kiểu phân vùng xung đột (*collision domain*) là theo từng module hoặc theo từng cổng. Một bộ lặp hỗ trợ phân vùng xung đột theo module cho không cho phép các trạm nối chung một module cùng gửi tín hiệu, nhưng cho phép các module hoạt động song song, độc lập. Nếu trạm đích nằm ở một module khác, bộ chuyển mạch sẽ sao chép bức điện và gửi tới module tương ứng. Một bộ lặp phân vùng xung đột theo từng cổng không những cho phép các module hoạt động song song, mà còn cho phép tất cả các cổng trên một module đồng thời tiếp nhận tín hiệu gửi. Cùng với cơ chế sao chép vào bộ đệm, mỗi bức điện sẽ chỉ được gửi ra cổng tương ứng với trạm đích.

Nguyên tắc hoạt động của LAN 802.3 chuyển mạch được ứng dụng rộng rãi trong hệ thống mạng công nghiệp. Với kỹ thuật chuyển mạch hiện đại, không những băng thông tổng thể của hệ thống được nâng cao, mà tính năng thời gian thực cũng được cải thiện đáng kể.

### 4.8.8 Fast Ethernet

Fast Ethernet là sự phát triển tiếp theo của Ethernet, được chuẩn hóa trong IEEE 802.3u. Fast Ethernet cho phép truyền với tốc độ 100 Mbit/s.

<!-- PAGE pdf=248 book=233 -->
Để đảm bảo tương thích với Ethernet, toàn bộ cơ chế giao tiếp và kiến trúc giao thức được giữ nguyên, duy chỉ có thời gian bit được giảm từ 100ns xuống 10ns. Về mặt kỹ thuật, cáp đồng trục loại 10BASE5 và 10BASE2 vẫn có thể sử dụng cho Fast Ethernet với chiều dài tối đa giảm xuống mười lần. Tuy nhiên, phương pháp nối mạng sử dụng đôi dây xoắn và bộ chia có ưu thế vượt trội, vì vậy tất cả các hệ Fast Ethernet đều không hỗ trợ cáp đồng trục. Ba loại cáp chuẩn cho Fast Ethernet được liệt kê trong bảng 4.11.

**Bảng 4.11: Một số loại cáp truyền Fast Ethernet thông dụng**

| Tên hiệu | Loại cáp | Chiều dài đoạn tối đa |
|---|---|---|
| 100BASE-T4 | Đôi dây xoắn hạng 3 | 100 m |
| 100BASE-TX | Đôi dây xoắn hạng 5 | 100 m |
| 100BASE-FX | Cáp quang | 2000 m |

Loại 100BASE-T4 sử dụng bốn đôi dây xoắn UTP hạng 3. Dải tần của hạng cáp này bị giới hạn ở 25MHz, trong khi mã Manchester sử dụng trong Ethernet thông thường tạo tần số tín hiệu cao gấp đôi so với tần số nhịp, tốc độ truyền trên mỗi đôi dây lẽ ra chỉ là 12,5 Mbit/s. Để đạt được tốc độ truyền 100 Mbit/s, một phương pháp mã hóa bit với tín hiệu ba mức thay vì hai mức được sử dụng ở đây. Đồng thời, 100BASE-T4 phải dùng tới bốn đôi dây xoắn (vì thế có ký hiệu T4), trong đó một đôi luôn truyền tín hiệu vào bộ chia, một đôi luôn truyền ra và hai đôi còn lại được sử dụng linh hoạt theo chiều đang truyền. Với ba đôi dây và ba mức tín hiệu, trong một nhịp có thể truyền được 4 bit, nâng tốc độ truyền tổng cộng lên 100 Mbit/s.

Với 100BASE-TX, đôi dây xoắn hạng 5 được sử dụng có khả năng làm việc ở tần số nhịp 125MHz và cao hơn nữa. Việc sử dụng hai đôi dây xoắn tạo khả năng truyền hai chiều đồng thời. Khác với 100BASE-T4, một phương pháp mã hóa bit có tên là *4B5B* được sử dụng ở đây. Dãy bit từ khung MAC được mã hóa lại thành các tổ hợp 5 bit trên đường truyền. Chỉ có 16 trong 32 tổ hợp biểu diễn dữ liệu, các tổ hợp còn lại được sử dụng cho đánh dấu, điều khiển và tín hiệu phần cứng.

Đối với mỗi loại mạng trên, việc nối dây có thể thông qua một bộ chia hoặc một bộ chuyển mạch. Một bộ chuyển mạch có chi phí cao hơn nhiều so với một bộ chia, nhưng nâng cao hiệu suất của hệ thống một cách đáng kể nhờ chức năng phân vùng xung đột.

<!-- PAGE pdf=249 book=234 -->
Loại 100BASE-FX cũng cho phép truyền hai chiều toàn phần, sử dụng hai sợi quang đa chế độ cho hai chiều. Đối với các ứng dụng đòi hỏi khoảng cách truyền lớn hoặc khả năng kháng nhiễu cao thì đây là giải pháp thích hợp.

### 4.8.9 High Speed Ethernet

*High Speed Ethernet* (HSE) là một công nghệ bus do *Fieldbus Foundation* (FF) phát triển trên cơ sở Fast Ethernet và cũng là một trong tám hệ bus được chuẩn hóa trong IEC 61158 vào cuối năm 1999. Với tốc độ truyền 100 Mbit/s, HSE được thiết kế cho việc nối mạng trên cấp điều khiển và điều khiển giám sát, bổ sung cho mạng H1 cấp thấp (xem 4.7). HSE sử dụng địa chỉ 48-bit và 64-byte khung MAC tối thiểu như Ethernet chuẩn, trong khi có thể đồng thời truyền các thông báo dịch vụ H1 cũng như các thông báo riêng của HSE. Bên cạnh đó, HSE hỗ trợ rất tốt việc dự phòng, đồng bộ thời gian cũng liên kết nhiều giao thức.

#### Kiến trúc giao thức

*Hình 4.46* mô tả kiến trúc giao thức HSE. Phía dưới, HSE sử dụng hoàn toàn lớp vật lý và lớp MAC theo IEEE 802.3. Cũng như nhiều hệ thống dựa trên Ethernet khác, lớp mạng sử dụng giao thức IP (*Internet Protocol*) và lớp vận chuyển sử dụng TCP (*Transmission Control Protocol*) hoặc UDP (*User Datagram Protocol*). Đặc biệt, HSE đã bổ sung mười một đặc tả, trong đó hầu hết thuộc lớp ứng dụng như qui định về các khối chức năng ứng dụng, các dịch vụ quản trị mạng, quản lý hệ thống, cơ chế dự phòng, truy nhập thiết bị trường...

#### Cấp phát địa chỉ động

High Speed Ethernet sử dụng các giao thức chuẩn DHCP (*Dynamic Host Control Protocol*) và IP (*Internet Protocol*) cũng như chức năng quản lý hệ thống để cấp phát động địa chỉ cho các trạm. Sau khi nhận được yêu cầu cấp địa chỉ từ một thiết bị, DHCP Server sẽ tìm một địa chỉ IP còn trống và cấp phát cho thiết bị đã yêu cầu. Tiếp theo, thiết bị thông báo cho phần quản lý hệ thống (*System Manager*) và được cấp phát một nhãn thiết bị vật lý (*Physical Device Tag*). Một khi địa chỉ và mối liên kết được thiết lập, phần quản lý hệ thống có thể nạp cấu hình xuống thiết bị.

<!-- PAGE pdf=250 book=235 -->
> **[HÌNH VẼ - Hình 4.46: Kiến trúc giao thức HSE]**
> - **Loại hình:** Sơ đồ kiến trúc giao thức phân lớp (ngăn xếp giao thức).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Lớp dưới cùng: `IEEE 802.3 (lớp Vật lý + MAC)`.
>   - Trên đó: `IP`.
>   - Trên IP: hai khối cạnh nhau `TCP` (trái) và `UDP` (phải).
>   - Trên TCP/UDP: khối rộng `Field Device Access Agent` (nằm trên TCP và phần lớn UDP) và khối `DHCP, SNTP SNMP` (bên phải, nằm trên UDP).
>   - Hàng trên cùng (trên Field Device Access Agent), từ trái sang phải: `HSE SMK`, `HSE LRE`, `H1 Interface 1`, `Bridge` (nối bằng đường nét đứt) tới `H1 Interface N`, `FBAP VFD 1` (bên trong có `OD`), nét đứt nối tới `FBAP VFD n` (bên trong có `OD`), và `HSE Management Agent` (trên khối DHCP, SNTP SNMP).
>   - Cột bên trái, chạy dọc từ trên xuống ngang mức Field Device Access Agent: `NMA VFD`, bên trong có `OD`, và các khối nét đứt `SMIB`, `NMIB`.
>   - Cột bên phải, chạy dọc từ mức DHCP/SNTP/SNMP xuống tới mức IEEE 802.3: `HSE MIB`.
> - **Chú giải dưới hình:**
>   - NMA: Network Management Agent (Điệp viên quản trị mạng)
>   - VFD: Virtual Field Device (Thiết bị trường ảo)
>   - OD: Object Directory (Thư mục đối tượng)
>   - SMIB: System Management Information Base (Cơ sở thông tin quản lý hệ thống)
>   - NMIB: Network Management Information Base (Cơ sở thông tin quản trị mạng)
>   - SMK: System Management Kernel (Nhân quản trị hệ thống)
>   - LRE: LAN Redundancy Entity
>   - DHCP: Dynamic Host Control Protocol (Giao thức điều khiển cấp phát địa chỉ động)
>   - SNTP: Simple Network Time Protocol (Giao thức thời gian mạng đơn giản)
>   - SNMP: Simple Network Management Protocol (Giao thức quản trị mạng đơn giản)
>   - FBFA: Function Block Application (Ứng dụng khối chức năng)
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Từ dưới lên: IEEE 802.3 (lớp vật lý + MAC) → IP → TCP/UDP → Field Device Access Agent và DHCP/SNTP/SNMP → các phần tử ứng dụng (HSE SMK, HSE LRE, các giao diện H1 Interface 1…N nối qua Bridge, các FBAP VFD 1…n mỗi cái có thư mục đối tượng OD, HSE Management Agent). NMA VFD (chứa OD, SMIB, NMIB) và HSE MIB là các khối quản trị trải dọc nhiều lớp. HSE dùng nguyên lớp vật lý và MAC của IEEE 802.3, lớp mạng IP, lớp vận chuyển TCP hoặc UDP.

#### Cấu trúc dự phòng

Về cơ bản, giải pháp dự phòng HSE dựa vào các cấu trúc và thành phần Ethernet thông dụng. Cả hai dạng dự phòng - dự phòng mạng và dự phòng thiết bị - đều được hỗ trợ. Một ví dụ cấu hình dự phòng tiêu biểu được minh họa trên *Hình 4.47*.

#### Khối chức năng linh hoạt

Khối chức năng (*Function Block*, FB) là một khái niệm trọng tâm trong Foundation Fieldbus H1 và HSE. Mở rộng mô hình khối chức năng cho các ứng dụng sản xuất gián đoạn, các khối chức năng linh hoạt (*Flexible Function Block*, FFB) được coi như phần mềm bao bọc, đại diện cho các thuật toán ứng dụng đặc biệt hoặc các cổng vào/ra tương tự cũng như số. Các ngôn ngữ chuẩn được định nghĩa trong IEC 61131-3 có thể sử dụng để tạo các khối chức năng linh hoạt, tương tự như với các khối chức năng thông thường. Cũng thông qua các khối chức năng linh hoạt này, việc liên kết với H1 cũng như với các hệ thống sử dụng giao thức khác được thực hiện một cách thống nhất.

<!-- PAGE pdf=251 book=236 -->
> **[HÌNH VẼ - Hình 4.47: Một cấu hình dự phòng HSE tiêu biểu]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (cấu hình dự phòng).
> - **Các thành phần & nhãn chữ trong hình:**
>   - `Switch A` và `Switch B` (hai bộ chuyển mạch).
>   - Một trạm máy tính (màn hình + máy) bên trái, nối tới Switch A (nét liền) và tới Switch B (nét chấm).
>   - Một cặp máy tính phía trên được khoanh tròn, nhãn `Thiết bị chủ dự phòng`, nối bằng nét chấm tới Switch B.
>   - `PLC` ở giữa, nối tới Switch A (nét liền) và Switch B (nét chấm).
>   - `Thiết bị liên kết A` và `Thiết bị liên kết B` (cạnh nhau); Thiết bị liên kết B được khoanh tròn, nhãn `Thiết bị dự phòng`. Thiết bị liên kết A nối tới Switch A (nét liền), Thiết bị liên kết B nối tới Switch B (nét chấm).
>   - Switch B và các đường nét chấm nối tới nó được khoanh vùng, nhãn `Phương tiện dự phòng`.
>   - Phía dưới: một đường bus với 4 thiết bị nhỏ, nhãn `Các thiết bị H1`, nối với cả hai thiết bị liên kết A và B.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Mạng gồm hai nhánh song song: nhánh chính qua Switch A (nét liền) và nhánh dự phòng qua Switch B (nét chấm) — minh họa dự phòng mạng (phương tiện truyền dự phòng) và dự phòng thiết bị (thiết bị chủ dự phòng, thiết bị liên kết dự phòng B). Các thiết bị H1 được kết nối vào HSE thông qua thiết bị liên kết A hoặc B.

### 4.8.10 Industrial Ethernet

Tại thời điểm tác giả biên soạn cuốn sách này, Industrial Ethernet (IE) chưa phải là một chuẩn quốc tế, mà chỉ là tên của một loạt các dòng sản phẩm do một số nhà sản xuất (trong đó có Synergetic, Siemens) đưa ra. Thực chất, IE chỉ là Ethernet với các thành phần mạng thích hợp trong môi trường công nghiệp. Ví dụ, loại cáp đồng trục bọc lót kép hoặc cáp đôi dây xoắn STP được sử dụng thay cho các loại cáp thông thường. Các phần cứng mạng như module giao diện, bộ chia hoặc router được thiết kế với kiểu dáng công nghiệp, có độ tin cậy cao, chịu được trong điều kiện làm việc khắc khe hơn so với mạng Ethernet văn phòng. Đặc biệt, các bộ chuyển mạch và các bộ chia thường được trang bị tính năng dự phòng. Bảng 4.12 so sánh một số tính năng giữa IE và Ethernet qua sản phẩm của Synergetic.

### 4.8.11 Ghi chú và tài liệu tham khảo

Tài liệu tham khảo về Ethernet rất phong phú, dưới dạng sách cũng như tạp chí và trên các trang Web. Danh sách dưới đây chỉ đưa ra một vài nguồn bạn đọc dễ tìm thấy. Tuy nhiên, về các hệ thống dẫn xuất như Fast Ethernet, HSE và Industrial Ethernet lại có rất ít tài liệu đề cập tới một cách chi tiết, ngoài các chuẩn công bố chính thức và các thông tin sản phẩm của các nhà sản xuất.

<!-- PAGE pdf=252 book=237 -->
**Bảng 4.12: So sánh một số tính năng sản phẩm Industrial Ethernet và Ethernet**

| | Sản phẩm Industrial Ethernet của Synergetic: Hubs | Sản phẩm Industrial Ethernet của Synergetic: Routers | Sản phẩm Industrial Ethernet của Synergetic: NIC's (Network Interface Cards) | Sản phẩm Ethernet văn phòng |
|---|---|---|---|---|
| Nhiệt độ làm việc | 0°C .. +60°C | 0°C .. +60°C | 0°C .. +60°C | 5°C .. +40°C |
| Chống cháy (UL) | X | X | X | tùy theo sản phẩm |
| Bảng mạch nhiều lớp (kháng nhiễu) | Có | Có | Có | Không |
| Kiểu bộ nối | DB-9 vặn ốc, RJ-45, quang | DB-9 vặn ốc, RJ-45, quang | DB-9 vặn ốc, RJ-45, quang | RJ-45 |
| Dự phòng (tích hợp) | Có | Có | - | Không |
| Vỏ hộp công nghiệp | Có | Có | - | Không |
| Nguồn | 24 VDC | 24 VDC | - | 110/220 VAC |

Ethernet được sử dụng nhiều nhất với tập giao thức TCP/IP, bạn đọc có thể tìm hiểu chi tiết về tập giao thức này trong tài liệu [1].

#### Tài liệu tham khảo

- [1] Andrew S. Tanenbaum: *Computer Networks*. 3th Edition, Prentice-Hall, 1998.
- [2] H.W. Johnson: *Fast Ethernet – Dawn of New Network*, Englewood Cliff, NJ.
- [3] Fieldbus Foundation, www.fieldbus.org.
- [4] Industrial Ethernet Association, www.industrialethernet.com.

<!-- PAGE pdf=253 book=NA -->
# Chương 5: Một số vấn đề trong tích hợp hệ thống

Chương này đề cập tới một số vấn đề liên quan tới bài toán tích hợp hệ thống sử dụng mạng truyền thông công nghiệp. Bên cạnh các vấn đề về thiết kế hệ thống mạng, việc đánh giá và lựa chọn giải pháp mạng cũng được bàn tới. Cuối cùng, các vấn đề liên quan tới chuẩn công nghiệp có vai trò quan trọng trong việc tích hợp hệ thống sẽ được thảo luận.

## 5.1 Thiết kế hệ thống mạng

### 5.1.1 Phân tích yêu cầu

#### Các yếu tố kỹ thuật

Khi thiết kế một hệ thống mạng ta cần quan tâm tới hàng loạt các yếu tố như cấu trúc mạng, khoảng cách truyền, chống nhiễu, kiểu thông tin cần trao đổi, kích cỡ bức điện, tốc độ hệ thống, trễ truyền thông, số lượng và mật độ các điểm vào/ra, chủng loại thiết bị điều khiển, sách lược điều khiển, khả năng tương thích, biện pháp an toàn hệ thống, đào tạo nhân lực, khả năng bảo trì và mở rộng trong tương lai. Các yếu tố liên quan tới môi trường làm việc như nhiễu điện từ, cấp an toàn điện, độ rung, chất ăn mòn, không gian và vị trí lắp đặt cũng cần được lưu ý.

#### Thiết kế mới, nâng cấp hoặc thay thế

Với một hệ thống được xây dựng mới hoàn toàn, nhà tích hợp hệ thống có nhiều sự lựa chọn hơn trong thiết kế mới. Vấn đề cần bàn sâu hơn là đối với các hệ thống đã và đang hoạt động. Khi các yếu tố kỹ thuật đã được khảo sát, nhà tích hợp hệ thống cần nghiên cứu và trao đổi với chủ đầu tư về sự lựa chọn giải pháp nâng cấp hoặc thay thế.

Một giải pháp nâng cấp có thể chỉ là tìm cách nối mạng các thiết bị đã có, hoặc nâng cấp một hệ thống mạng cũ lạc hậu trong khi sử dụng tối đa

<!-- PAGE pdf=254 book=239 -->
các thành phần có sẵn. Giải pháp nâng cấp có thể tiết kiệm cho đầu tư, tuy nhiên có thể sẽ không thỏa mãn được một số chức năng theo yêu cầu đặt ra và có thể gây ra các vấn đề trong sự không tương thích giữa các thành phần mới và cũ.

Một giải pháp thay thế đưa ra một thiết kế hoàn toàn mới cho một hệ thống lạc hậu. Bên cạnh bổ sung các thành phần hệ thống mạng mới thì ở đây việc thay mới các thiết bị và là điều khó tránh khỏi. Thiết kế mới có thể đưa ra một giải pháp nhất quán, tuy nhiên đầu tư cao có thể làm giảm tính thuyết phục của dự án.

#### Giá thành, tính sẵn sàng và khả năng hỗ trợ

Nếu so sánh tới đầu tư tổng thể cho thời gian 15-20 năm kể cả chi phí cho phát triển, lắp đặt, đưa vào vận hành và bảo trì, giá mua một hệ thống điều khiển thông thường chỉ chiếm khoảng 20%. Hơn nữa, độ tin cậy và tính sẵn sàng của hệ thống cũng là các yếu tố then chốt quyết định tới lợi nhuận của một dự án đầu tư. Vì vậy, việc đánh giá lợi thế lâu dài do sử dụng bus trường đem lại là một điều rất quan trọng, ảnh hưởng tới quyết định đầu tư và quyết định giải pháp.

Tuy nhiên, trong thực tế nhiều nhà tích hợp hệ thống cũng như nhiều nhà đầu tư e ngại việc đưa vào sử dụng công nghệ bus trường bởi lý do về hiểu biết cũng như lý do bảo thủ. Áp dụng công nghệ mới đòi hỏi phải đầu tư cho tìm hiểu và nghiên cứu thử nghiệm, trong khi vẫn tồn tại một sự mạo hiểm trong đầu tư. Cũng phải nói rằng, nếu như một giải pháp cổ điển vẫn hoạt động hiệu quả cả về mặt kỹ thuật cũng như về mặt kinh tế thì ít có lý do phải từ bỏ. Song với một tình thế cạnh tranh và toàn cầu hóa như hiện nay, ngay cả các tập đoàn công nghệ tự động hóa có tên tuổi nhất cũng phải tự tiến hóa và thay đổi tư duy về giải pháp tích hợp hệ thống.

### 5.1.2 Các bước tiến hành

Dựa vào các yêu cầu cụ thể như đã nêu, quá trình thiết kế và đưa vào vận hành một hệ thống mạng có thể tiến hành theo các bước sau đây:

- Lựa chọn kiến trúc điều khiển: Điều khiển tập trung, điều khiển phân tán kiểu DCS hoặc điều khiển phân tán trường.
- Lựa chọn giải pháp mạng: Giải pháp mạng nhiều khi cũng phụ thuộc vào giải pháp hệ thống, song trong thực tế vẫn có thể có một vài sự lựa chọn. Thông thường ta có thể lựa chọn một tổ hợp giải

<!-- PAGE pdf=255 book=240 -->
pháp bus hệ thống và bus trường "ăn ý" với nhau, như sẽ trình bày chi tiết trong mục 5.2.

- Lựa chọn cơ chế giao tiếp: Cơ chế hỏi đáp tuần tự, vào/ra tuần hoàn hay không tuần hoàn, chào hàng/đặt hàng, lập lịch hoặc không lập lịch, vào/ra theo sự kiện hoặc thông báo theo yêu cầu.
- Lựa chọn thiết bị: Đánh giá hiệu suất làm việc của các thiết bị trên cơ sở thời gian cập nhật dữ liệu vào/ra, độ rung của chu kỳ điều khiển và hiệu suất thực hiện thuật toán điều khiển. Khảo sát các đặc tính truyền thông của các thiết bị như tốc độ truyền, cơ chế giao tiếp, kiểu giao tiếp, chứng chỉ tương thích giao thức.
- Thiết kế cấu trúc mạng: Sử dụng cấu trúc mạng thích hợp như đường trục/đường nhánh, mạch vòng, hình sao hoặc cây, đảm bảo được các yêu cầu về số trạm, tốc độ truyền và khoảng cách truyền.
- Chọn cấu hình các bộ nguồn cho mạng: Đánh giá và tính toán công suất các bộ nguồn cấp sao cho phù hợp với số trạm, kiểu thiết bị và cáp nối/bộ nối cũng như thỏa mãn các yêu cầu về chống nhiễu, chống cháy nổ.
- Đặt cấu hình mạng: Sử dụng các máy tính với phần mềm cấu hình mạng, các công cụ cấu hình chuyên dụng, các công tắc và chốt tại thiết bị để đặt địa chỉ, tốc độ truyền, quan hệ giao tiếp,... Đối với nhiều hệ thống, việc đặt cấu hình mạng liên quan trực tiếp tới lập trình ứng dụng.
- Tiếp đất: Nối các đường dây trung tính của nguồn DC cũng như vỏ bọc với đất có trở kháng thấp. Nếu sử dụng nhiều nguồn cấp, chỉ sử dụng đường tiếp đất tại một nguồn, tốt nhất là gần với trung tâm của mạng.
- Chạy thử: Kiểm tra hoạt động truyền thông với nhiều sách lược thử khác nhau, có thể với một số hoặc toàn bộ các thiết bị bật nguồn. Lưu ý rằng hầu hết các lỗi truyền thông liên quan tới cáp truyền, trở đầu cuối, tiếp đất, nguồn cho mạng, địa chỉ và tốc độ truyền.
- Chẩn đoán lỗi: Lỗi thiết bị, lỗi hở mạch, nhiễu điện từ, tín hiệu méo hoặc suy giảm có thể nhận biết bằng nhiều phương pháp. Một số lỗi có thể phát hiện bằng cách tách một phần mạng ra và quan sát phần còn lại. Có thể sử dụng các công cụ chuyên dụng như *bus monitor* hoặc các máy lập trình với các phần mềm cấu hình mạng để chẩn đoán. Phần trình bày trong chương 2 chính là các kiến thức cơ sở quan trọng giúp ích cho việc phân tích và chẩn đoán lỗi.

<!-- PAGE pdf=256 book=241 -->
## 5.2 Đánh giá và lựa chọn giải pháp mạng

Từ nhiều năm nay, các chủ đề bàn cãi trong việc tích hợp hệ thống dựa trên cơ sở mạng truyền thông công nghiệp đã không còn là vấn đề "nên" hay "không nên", mà thường xoay quanh câu hỏi "mạng gì?". Sự hiện diện của hàng loạt các hệ thống truyền thông công nghiệp khác nhau trong kỹ thuật tự động hóa mang đến cho người sử dụng nhiều cơ hội lựa chọn, nhưng cũng không ít thách thức. Vấn đề mấu chốt khi đánh giá, lựa chọn một giải pháp không chỉ nằm ở yêu cầu về các đặc tính kỹ thuật, mà còn liên quan tới độ linh hoạt, khả năng mở rộng và giá thành tổng thể của hệ thống.

Mỗi hệ thống truyền thông công nghiệp có những thế mạnh riêng và được trọng dụng trong một số lĩnh vực nhất định. Trong một tương lai gần, khó có một loại nào có thể chiếm được ưu thế tuyệt đối. Cũng chính vì vậy, cố gắng chuẩn hóa một hệ bus trường thống nhất trong khuôn khổ IEC 61158 đã không thành như mục đích đặt ra ban đầu. Thay vào đó, các thành viên trong ban xây dựng chuẩn và các đại gia tự động hóa đã phải ngồi lại với nhau nhiều lần và vào cuối năm 1999 đã đưa ra một giải pháp thỏa hiệp gồm nhiều hệ bus thông dụng. Bên cạnh chuẩn IEC 1158-2 cũ thì PROFIBUS, P-Net, WorldFIP, INTERBUS, ControlNet, SwiftNet và Foundation Fieldbus's HSE đã được đưa vào. Chuẩn mới này vẫn đang tiếp tục được phát triển và cho đến nay cũng đã bao gồm cả Foundation Fieldbus H1, Ethernet/IP và PROFInet.

Đối với các nhà làm công việc thiết kế và tích hợp hệ thống, việc đánh giá giải pháp không phải bao giờ cũng là điều dễ dàng. Để có một quyết định đúng đắn trong việc chọn lựa một hệ thống bus, hoặc cũng có khi phải kết hợp một vài hệ thống cho một giải pháp tự động hóa, ta phải chú ý tới không ít những khía cạnh kỹ thuật cũng như đặc điểm ứng dụng cụ thể. Dưới đây, tác giả đưa ra một qui trình lựa chọn giải pháp mạng lần lượt dựa theo 4 tiêu chí: Đặc thù của cấp ứng dụng, đặc thù của lĩnh vực ứng dụng, yêu cầu kỹ thuật chi tiết và yêu cầu kinh tế.

### 5.2.1 Đặc thù của cấp ứng dụng

Ngay trong chương mở đầu, phần 1.3 đã phân tích rất rõ đặc thù của các cấp ứng dụng và yêu cầu đối với các hệ thống mạng truyền thông công nghiệp tương ứng. Trong thực tế ngày nay, chúng ta chỉ cần tập trung vào

<!-- PAGE pdf=257 book=242 -->
hai cấp là bus hệ thống (bus điều khiển) và bus trường (bus thiết bị). Sự khác nhau về yêu cầu giữa hai cấp này thể hiện ở các điểm sau đây:

- Bus hệ thống yêu cầu tốc độ truyền cao hơn nhiều so với bus trường.
- Số lượng trạm ghép nối với bus hệ thống thường ít hơn hơn ở bus trường, chủng loại thiết bị ghép nối với bus hệ thống cũng đồng nhất hơn.
- Bus hệ thống đòi hỏi tính năng thời gian thực ít ngặt nghèo hơn bus trường.

Có thể nói, việc lựa chọn bus hệ thống ngày nay gần như xoay quanh một số không nhiều hệ dựa trên nền Ethernet, trong khi sự lựa chọn đối với bus trường lớn hơn nhiều. Gần đây có xu hướng xuất hiện một số tổ hợp công nghệ như HSE với Foundation Fieldbus H1, PROFInet với PROFIBUS và AS-i, Ethernet/IP với ControlNet và DeviceNet. Đây chính là một yếu tố tiếp thị quan trọng, có lợi cho các nhà sản xuất nhưng đồng thời cũng dễ cho người sử dụng khi phải đứng trước một sự lựa chọn.

### 5.2.2 Đặc thù của lĩnh vực ứng dụng

Khi xây dựng một giải pháp ứng dụng mạng truyền thông công nghiệp, ta phải quan tâm tới qui mô và đặc thù của lĩnh vực ứng dụng. Có thể kể ra một số các lĩnh vực ứng dụng tiêu biểu như:

- Tự động hóa các thiết bị và máy móc đơn lẻ
- Tự động hóa quá trình
- Tự động hóa xí nghiệp
- Tự động hóa tòa nhà
- Điều khiển và giám sát các hệ thống giao thông-vận tải
- Điều phối và giám sát các hệ thống phân phối năng lượng.

#### Tự động hóa các thiết bị và máy móc đơn lẻ

Tự động hóa các thiết bị và máy móc đơn lẻ bao gồm các lĩnh vực điều khiển cần cẩu, điều khiển thang máy, điều khiển máy công cụ, điều khiển robot, điều khiển phương tiện giao thông. Ở đây hầu như người ta chỉ quan tâm tới nhiệm vụ điều khiển tự động, còn phần điều khiển giám sát nếu có thì cũng chỉ dừng lại ở chức năng giao diện người-máy đơn giản. Các bài toán điều khiển có thể rất khác nhau, từ điều khiển logic tới điều

<!-- PAGE pdf=258 book=243 -->
khiển quá trình và điều khiển chuyển động. Đặc thù của các ứng dụng này là yêu cầu rất cao về tính năng thời gian thực, trong khi lượng dữ liệu trao đổi không lớn. Các máy móc, thiết bị được sản xuất hàng loạt, vì vậy đầu tư cho giải pháp điều khiển trên một thành phẩm phải thật tiết kiệm. Các yêu cầu này dẫn đến phải sử dụng các giải pháp bus thiết bị với kiến trúc giao thức đơn giản, phù hợp cho ghép nối trực tiếp các cảm biến và cơ cấu chấp hành, có tính tiền định và giá thành thấp. Một vài ví dụ tiêu biểu là CAN, AS-i, SwiftNet và Sercos.

#### Tự động hóa quá trình

Tự động hóa công nghiệp thường được chia thành hai mảng là *tự động hóa quá trình* (*process automation*) và tự động hóa xí nghiệp (*factory automation*), tương ứng với hai lĩnh vực ứng dụng cơ bản là công nghiệp chế biến, khai thác (*process industry*) và công nghiệp chế tạo, lắp ráp (*manufacturing*). Công nghiệp chế biến và khai thác bao gồm các ngành dầu khí, than, hóa dầu, hóa chất, thực phẩm, dược phẩm, điện lực, xi măng, giấy, ... Các ngành còn lại như xe hơi, chế tạo máy công cụ, luyện kim, cán thép, điện tử được xếp vào công nghiệp chế tạo, lắp ráp.

Đặc thù của các ngành công nghiệp khai thác và chế biến là các quá trình liên tục diễn biến chậm. Vì vậy tần suất trao đổi dữ liệu thấp, tuy nhiên bức điện thường dài để đủ chứa thông tin về các biến tương tự. Công nghệ bus trường ở đây không đòi hỏi tốc độ cao, nhưng độ phủ mạng lớn, phải có tính tiền định và có sự lựa chọn cho phù hợp trong môi trường dễ cháy nổ. Không nghi ngờ gì, hai công nghệ bus trường đi đầu trong lĩnh vực này là Foundation Fieldbus H1 và PROFIBUS-PA.

#### Tự động hóa xí nghiệp

Trong các ngành công nghiệp chế tạo và lắp ráp, bài toán điều khiển logic và điều khiển trình tự đóng vai trò trung tâm, nếu không kể tới bài toán điều khiển máy móc và thiết bị đơn lẻ, điều khiển chuyển động. Các hệ thống điều khiển và giám sát ở đây thường có qui mô nhỏ hơn so với trong công nghiệp chế biến, lượng dữ liệu cần trao đổi thường ít hơn nhưng có yêu cầu cao hơn về thời gian phản ứng. Các giải pháp mạng tiêu biểu là INTERBUS, DeviceNet, PROFIBUS-DP và AS-i.

#### Tự động hóa tòa nhà

Tự động hóa tòa nhà là một lĩnh vực ứng dụng có nhiều tiềm năng, đặc biệt tại các khu vực đang phát triển xây dựng mạnh như ở Việt Nam. Các

<!-- PAGE pdf=259 book=244 -->
tòa nhà công sở, các khách sạn, các sân bay và ngay cả các nhà chung cư cũng có nhu cầu tự động hóa cao. Các hệ thống lò sưởi, điều hòa nhiệt độ, hệ thống đóng mở cửa, hệ thống thang máy, hệ thống chiếu sáng, hệ thống cảnh báo cháy,... đều là các đối tượng cần điều khiển và giám sát từ trung tâm. Tuy các bài toán điều khiển không phải quá phức tạp, nhưng số lượng các thiết bị thì rất lớn và chủng loại thì đa dạng. Một số công nghệ bus có ưu thế trong lĩnh vực này là LON, EIB và gần đây là truyền thông qua đường điện lực.

#### Các hệ thống giao thông-vận tải

Các hệ thống điều khiển và giám sát trong lĩnh vực giao thông, ví dụ điều khiển giao thông đô thị, đường sắt, hàng hải hoặc hàng không là các hệ thống có cấu trúc phân tán một cách tự nhiên. Các bài toán tiêu biểu trong lĩnh vực này điều khiển tín hiệu ở các nút giao thông, điều khiển phân luồng giao thông, điều động phương tiện giao thông và trong tương lai là các hệ thống xe tự hành. Việc nối mạng có thể thực hiện qua nhiều phương thức khác nhau, ví dụ qua đường điện lực, qua sóng vô tuyến, qua đường điện thoại. Đến nay, hầu hết các ứng dụng này đều dựa trên các giải pháp đặc biệt, đóng kín. Tuy nhiên, ở đây ta cũng có thể nghĩ tới áp dụng một số hệ thống mạng công nghiệp chuẩn như INTERBUS hoặc PROFIBUS-DP kết hợp với sử dụng cáp quang, hoặc giao thức Modbus kết hợp qua đường điện lực hoặc điện thoại công cộng.

#### Các hệ thống phân phối năng lượng

Tương tự như các hệ thống giao thông, các mạng lưới phân phối năng lượng như cung cấp điện, nước, ga đều có bản chất lai và phân tán một cách tự nhiên. Đặc biệt, điều phối và giám sát các mạng điện lực quốc gia là một bài toán tương đối phức tạp bởi mức độ trải rộng và phân tán cao, mô hình bất định, tính năng thời gian thực ngặt nghèo. Việc sử dụng các công nghệ truyền thông qua đường điện lực, hoặc đường cáp quang kết hợp với một số giao thức chuẩn như MODBUS có thể là một giải pháp hợp lý.

### 5.2.3 Yêu cầu kỹ thuật chi tiết

Một phương pháp được áp dụng phổ biến khi lựa chọn một hệ thống bus là phương pháp loại trừ dần dựa trên cơ sở các tiêu chuẩn kỹ thuật như sau:

<!-- PAGE pdf=260 book=245 -->
- Cấu trúc: Topology, chiều dài tối đa của mạng, số trạm tối đa trong một đoạn (*segment*).
- Đặc tính thời gian: Tính năng thời gian thực (đủ nhanh, kịp thời, dự đoán được), thời gian phản ứng tiêu biểu.
- Khả năng truyền tải dữ liệu: Tốc độ tối đa và độ dài dữ liệu hữu ích tối đa trong một bức điện (*telegram*).
- Đồng tải nguồn: Khả năng cung cấp nguồn của bus cho các thiết bị tham gia (trạm).
- Độ linh hoạt: Khả năng lắp đặt và thay thế các trạm trong khi vận hành, khả năng mở rộng hệ thống (ví dụ khi mở rộng sản xuất).
- Độ an toàn: Loại trừ khả năng gây cháy nổ, gây các ảnh hưởng xấu tới môi trường xung quanh.
- Độ bền vững, tin cậy: Hoạt động ổn định trong khi có ảnh hưởng, nhiễu từ môi trường xung quanh.
- Chuẩn hóa: Điều kiện cho khả năng tương tác, tính năng mở của hệ thống, tránh lạc hậu trong tương lai.
- Công cụ hỗ trợ: Phần mềm quản trị mạng, hỗ trợ giám sát, chẩn đoán sự cố.

Đối với một ứng dụng cụ thể, có thể có nhiều giải pháp tỏ ra thích hợp mà chỉ khác nhau ở một số điểm nhỏ. Trong những trường hợp như vậy, cần phân tích và đánh giá một cách thận trọng, kỹ lưỡng. Ngay cả trong các thông số kỹ thuật tưởng chừng tương đương, nhưng lại khác nhau một cách cơ bản, vì thế đòi hỏi phải cân nhắc thận trọng. Ví dụ, không phải trong một lĩnh vực ứng dụng nào cũng cần một hệ thống bus có tốc độ truyền tải dữ liệu thật cao mà yếu tố quan trọng hơn là thời gian phản ứng phải nhỏ và dự đoán trước được.

### 5.2.4 Yêu cầu kinh tế

Trong yêu cầu mang tính chất kinh tế ta cần xét hai yếu tố chính:

- Giá thành tổng thể: Tổng hợp giá thành trang thiết bị, công thiết kế, lắp đặt và bảo trì
- Hiện trạng thị trường: Cơ hội mua sắm thiết bị và dịch vụ.

Kinh nghiệm thực tế cho thấy, người sử dụng thường hay coi nhẹ việc hạch toán giá thành tổng thể trong khi quá tập trung vào các đặc tính kỹ thuật và giá cả trang thiết bị phần cứng. Ví dụ, trình độ và kinh nghiệm

<!-- PAGE pdf=261 book=246 -->
sẵn có cũng như giá dịch vụ thiết kế, lắp đặt và bảo trì đóng vai trò rất quan trọng trong đầu tư tổng thể và lâu dài.

Trong hoàn cảnh Việt nam, việc mua sắm các thiết bị, công cụ phần mềm cũng như các dịch vụ hỗ trợ có nhiều hạn chế, vì vậy yếu tố hiện trạng thị trường, kiến thức và kinh nghiệm sẵn có ảnh hưởng lớn tới một quyết định. Tuy nhiên, ta cũng cần thận trọng với thói quen và sự ảnh hưởng của nhãn mác, cũng như không nên cố giữ những mặc cảm, định kiến về một hệ thống nào. Cũng như bất cứ lĩnh vực nào trong điện tử, tin học, các công nghệ bus trường có những đổi mới, tiến bộ không ngừng. Xu hướng thâm nhập của Ethernet vào cấp điều khiển và cấp chấp hành là một ví dụ tiêu biểu.

## 5.3 Một số chuẩn phần mềm tích hợp hệ thống

### 5.3.1 Chuẩn IEC 61131-5

#### Mô hình giao tiếp mạng

Đối tượng của chuẩn IEC 61131-5 là các dịch vụ do các thiết bị điều khiển khả trình (PLC) thực hiện, hoặc các dịch vụ các PLC có thể yêu cầu từ các thiết bị khác, thể hiện qua các hàm/khối chức năng sử dụng khi lập trình với IEC 61131-5. Phạm vi của chuẩn này vì vậy bó hẹp ở việc giao tiếp giữa các PLC hoặc giữa PLC và một thiết bị khác.

#### Dịch vụ giao tiếp

Thông tin trạng thái và chỉ thị sự cố của các thành phần:

- Thiết bị điều khiển khả trình (tổng thể)
- Vào/ra
- Bộ xử lý trung tâm
- Cung cấp nguồn
- Bộ nhớ
- Hệ thống truyền thông

Lưu ý rằng, status cung cấp thông tin về trạng thái của thiết bị điều khiển và các thành phần phần cứng, phần rắn của nó, không quan tâm tới

<!-- PAGE pdf=262 book=247 -->
thông tin cấu hình. Dữ liệu trạng thái cũng không cung cấp thông tin về quá trình được điều khiển cũng như chương trình ứng dụng trên PLC.

> **[HÌNH VẼ - Hình 5.1: Mô hình giao tiếp mạng theo IEC 61131]**
> - **Loại hình:** Sơ đồ cấu trúc mạng (mô hình Client/Server).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Khối trên cùng: `Máy tính ĐKGS` (máy tính điều khiển giám sát), đường nối xuống có nhãn `Client`.
>   - Khối hình chữ nhật bo tròn ở giữa: `Hệ thống mạng truyền thông`.
>   - Phía dưới mạng, ba nhánh từ trái sang phải:
>     - Nhãn `Client` → khối `Các thiết bị khác có giao tiếp với PLC`.
>     - Nhãn `Client` → khối `PLC1`.
>     - Nhãn `Server` → khối `PLC2`.
>   - Khối dưới cùng: `Máy móc hoặc quá trình kỹ thuật`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Máy tính ĐKGS (vai trò Client), các thiết bị khác có giao tiếp với PLC (Client), PLC1 (Client) và PLC2 (Server) cùng nối vào hệ thống mạng truyền thông. PLC1 và PLC2 cùng nối xuống khối "Máy móc hoặc quá trình kỹ thuật" mà chúng điều khiển. Hình minh họa phạm vi chuẩn IEC 61131-5: giao tiếp giữa các PLC hoặc giữa PLC với thiết bị khác, trong đó một PLC có thể đóng vai trò client (yêu cầu dịch vụ) hoặc server (đáp ứng dịch vụ).

Các dịch vụ được liệt kê trong bảng 5.1 dưới đây. Tuy nhiên, một PLC không bắt buộc phải cung cấp tất cả các dịch vụ này. Tên các khối chức năng hoặc hàm tương ứng được liệt kê trong bảng 5.2.

**Bảng 5.1: Các dịch vụ giao tiếp cho PLC**

| STT | Các dịch vụ giao tiếp cho PLC | PLC yêu cầu | PLC đáp ứng | Khối chức năng có sẵn |
|---|---|---|---|---|
| 1 | Kiểm tra thiết bị | X | X | X |
| 2 | Thu thập dữ liệu | X | X | X |
| 3 | Điều khiển | X | X | X |
| 4 | Đồng bộ hóa giữa các chương trình ứng dụng | X | X | X |
| 5 | Báo động | X | 0 | X |
| 6 | Thực hiện chương trình và điều khiển vào/ra | 0 | X | 0 |
| 7 | Truyền nạp chương trình ứng dụng | 0 | X | 0 |
| 8 | Quản lý nối | X | X | X |

<!-- PAGE pdf=263 book=248 -->
**Bảng 5.2: Các khối chức năng giao tiếp (CFB)**

| STT | Chức năng | Tên khối chức năng hoặc hàm |
|---|---|---|
| 1 | Định địa chỉ các biến từ xa | REMOTE_VAR |
| 2 | Kiểm tra thiết bị | STATUS, USTATUS |
| 4 | Thu thập dữ liệu kiểu hỏi tuần tự | READ, |
| 5 | Thu thập dữ liệu kiểu lập trình | USEND, URCV |
| 6 | Điều khiển tham số | WRITE, |
| 7 | Điều khiển liên động | SEND, RCV |
| 8 | Báo động được lập trình | NOTIFY, ALARM |
| 9 | Quản lý nối | CONNECT |

Lưu ý: Các khối chức năng UXXX thể hiện các dịch vụ không cần yêu cầu (*unsolicited services*).

#### Kiểm tra thiết bị

Các khối chức năng STATUS và USTATUS hỗ trợ việc PLC kiểm tra trạng thái của các thiết bị tự động hóa khác.

#### Thu thập dữ liệu

Dữ liệu trong các thiết bị khác có thể được biểu diễn qua các biến. Có hai phương pháp để PLC truy nhập các dữ liệu này sử dụng các CFB:

- Hỏi tuần tự (*polled*): PLC sử dụng khối chức năng READ để đọc giá trị của một hoặc nhiều biến tại thời điểm được chương trình ứng dụng trong PLC xác định. Việc truy nhập các biến này có thể do các thiết bị kiểm soát.
- Lập trình: Thời điểm dữ liệu cung cấp cho PLC được quyết định bởi các thiết bị khác. Các khối URCV/USEND được sử dụng trong các chương trình ứng dụng PLC để nhận dữ liệu từ và gửi dữ liệu đến các thiết bị khác.

#### Điều khiển

Hai phương pháp điều khiển cần được PLC hỗ trợ: điều khiển tham số (*parametric*) và điều khiển khóa liên động (*interlocked*)

- Điều khiển tham số: Hoạt động của các thiết bị được điều khiển bằng cách thay đổi các tham số của chúng. PLC sử dụng khối WRITE để thực hiện hoạt động này từ một chương trình ứng dụng.

<!-- PAGE pdf=264 book=249 -->
- Điều khiển khóa liên động: Một client yêu cầu server thực hiện một phép toán ứng dụng và thông báo kết quả cho client. PLC sử dụng các khối SEND và RCV để thực hiện vai trò client and server.

#### Báo động

Một PLC có thể gửi các báo động tới các client khi một sự kiện xảy ra. Client có thể thông báo lại đã xác nhận tới bộ điều khiển. PLC sử dụng các khối chức năng ALARM và NOTIFY trong các chương trình ứng dụng để gửi các thông báo cần xác nhận và không cần xác nhận.

#### Quản lý các mối liên kết

Các chương trình ứng dụng trong PLC sử dụng khối CONNECT để quản lý các mối liên kết.

### 5.3.2 OPC (OLE for Process Control)

#### Giới thiệu chung

Tiến bộ của các hệ thống bus trường cùng với sự phổ biến của các thiết bị cận trường thông minh là hai yếu tố quyết định tới sự chuyển hướng sang cấu trúc phân tán trong các giải pháp tự động hóa. Sự phân tán hóa này một mặt mang lại nhiều ưu thế so với cấu trúc xử lý thông tin tập trung cổ điển, như độ tin cậy và tính linh hoạt của hệ thống, nhưng mặt khác cũng tạo ra hàng loạt thách thức mới cho giới sản xuất cũng như cho người sử dụng. Một trong những vấn đề thường gặp phải là việc tích hợp hệ thống. Tích hợp theo chiều ngang đòi hỏi khả năng tương tác giữa các thiết bị tự động hóa của nhiều nhà sản xuất khác nhau. Bên cạnh đó, tích hợp theo chiều dọc đòi hỏi khả năng kết nối giữa các ứng dụng cơ sở như đo lường, điều khiển với các ứng dụng cao cấp hơn như điều khiển giám sát và thu thập dữ liệu (*supervisory control and data acquisition*, SCADA), giao diện người-máy (*human-machine interface*, HMI) và hệ thống điều hành sản xuất (*manufacturing execution system*, MES). Việc sử dụng một chuẩn giao diện vì vậy trở thành một điều kiện tiên quyết. Tiêu biểu cho hướng đi này là chuẩn OPC, được chấp nhận rộng rãi trong các ứng dụng tự động hóa quá trình công nghiệp.

Dựa trên mô hình đối tượng thành phần (D)COM của hãng Microsoft, OPC định nghĩa thêm một số giao diện cho khai thác dữ liệu từ các quá trình kỹ thuật, tạo cơ sở cho việc xây dựng các ứng dụng điều khiển phân

<!-- PAGE pdf=265 book=250 -->
tán mà không bị phụ thuộc vào mạng công nghiệp cụ thể. Trong thời điểm hiện nay, OPC cũng như COM tuy mới được thực hiện trên nền Windows, song đã có nhiều cố gắng để phổ biến sang các hệ điều hành thông dụng khác.

Chính vì OPC được xây dựng trên cơ sở mô hình thành phần COM, nên có thể sử dụng qua nhiều phương pháp khác nhau, bằng nhiều ngôn ngữ lập trình khác nhau. Để khai thác một cách thật hiệu quả các dịch vụ OPC, người lập trình phải hiểu khá rõ về công nghệ hướng đối tượng và phần mềm thành phần nói chung và COM nói riêng.

Với mục đích ban đầu là thay thế cho các dạng phần mềm kết nối như trình điều khiển vào/ra (I/O-Drivers) và DDE, OPC qui định một số giao diện chuẩn cho các chức năng như:

- Khai thác, truy nhập dữ liệu quá trình (*Data Access*) từ nhiều nguồn khác nhau (PLC, các thiết bị trường, bus trường, cơ sở dữ liệu,..).
- Xử lý sự kiện và sự cố (*Event and Alarm*).
- Truy nhập dữ liệu quá khứ (*Historical Access*).
- Trao đổi dữ liệu giữa các hệ thống công cụ phần mềm (*Data Exchange*).

Trong tương lai OPC sẽ hỗ trợ các chức năng khác như an hoàn hệ thống (*Security*) và điều khiển mẻ (*Batch*). OPC sử dụng cơ chế COM/COM để cung cấp các dịch vụ truyền thông cho tất cả các ứng dụng hỗ trợ COM. Có thể kể ra hàng loạt các ưu điểm của việc sử dụng OPC như:

- Cho phép các ứng dụng khai thác, truy nhập dữ liệu theo một cách đơn giản, thống nhất.
- Hỗ trợ truy nhập dữ liệu theo cơ chế hỏi tuần tự (*polling*) hoặc theo sự kiện (*event-driven*).
- Được tối ưu cho việc sử dụng trong mạng công nghiệp.
- Kiến trúc không phụ thuộc vào nhà cung cấp thiết bị
- Linh hoạt và hiệu suất cao
- Sử dụng được từ hầu hết các công cụ phần mềm SCADA thông dụng, hoặc bằng một ngôn ngữ bậc cao (C++, Visual Basic, Delphi,..).

<!-- PAGE pdf=266 book=251 -->
#### Tổng quan về kiến trúc OPC

OPC được xây dựng dựa trên ý tưởng ứng dụng công nghệ COM nhằm đơn giản hóa, chuẩn hóa việc khai thác dữ liệu từ các thiết bị cận trường và thiết bị điều khiển, tương tự như việc khai thác một hệ thống cơ sở dữ liệu thông thường. Giống như COM, OPC không qui định việc thực hiện khai thác cụ thể, mà chỉ định nghĩa một số giao diện chuẩn. Thay cho việc dùng C/C++ dùng để định nghĩa một giao diện lập trình như thông thường, ngôn ngữ dùng ở đây (gọi là *interface definition language* hay IDL) không phụ thuộc vào nền cài đặt hay ngôn ngữ lập trình.

Cốt lõi của OPC là một chương trình phần mềm phục vụ gọi là *OPC-Server*, trong đó chứa các mục dữ liệu (*OPC-Item*) được tổ chức thành các nhóm (*OPC-Group*). Thông thường, một OPC-Server đại diện một thiết bị thu thập dữ liệu như PLC, RTU, I/O hoặc một cấu hình mạng truyền thông. Các OPC-Items sẽ đại diện cho các biến quá trình, các tham số điều khiển, các dữ liệu trạng thái thiết bị, v.v... Cách tổ chức này cũng tương tự như trong các hệ thống cơ sở dữ liệu quan hệ quen thuộc với các cấp là *nguồn dữ liệu* (*data source*), *bảng dữ liệu* (*table*) và *trường dữ liệu* (*field*).

> **[HÌNH VẼ - Hình 5.2: Kiến trúc sơ lược của OPC]**
> - **Loại hình:** Sơ đồ khối kiến trúc phần mềm.
> - **Các thành phần & nhãn chữ trong hình:**
>   - Bên trái trên: khối `Visual Basic, VB Scripts,...`.
>   - Bên trái dưới: khối `C++, Java, Delphi,...`.
>   - Mũi tên hai chiều phía trên (giữa khối VB và OPC Server): `Automation Interface`.
>   - Mũi tên hai chiều phía dưới (giữa khối C++ và OPC Server): `Custom Interfaces`.
>   - Khối giữa lớn: `OPC Server`, bên trong có các khối xếp chồng (nhiều nhóm) `OPC Group` chứa `-Item`, `-Item`.
>   - Mũi tên hai chiều bên phải: `Giao thức riêng`.
>   - Khối dọc ngoài cùng bên phải: `Các thiết bị tự động hóa`.
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Các ứng dụng client viết bằng Visual Basic, VB Scripts truy nhập OPC Server qua Automation Interface; các ứng dụng viết bằng C++, Java, Delphi truy nhập qua Custom Interfaces. OPC Server chứa nhiều OPC Group, mỗi nhóm gồm các Item. OPC Server giao tiếp với các thiết bị tự động hóa qua giao thức riêng (của nhà sản xuất thiết bị). Tất cả các kết nối đều là hai chiều.

Như được minh họa trên *Hình 5.2*, hai kiểu đối tượng thành phần quan trọng nhất trong kiến trúc OPC là OPC-Server và OPC-Group. Trong khi OPC-Server có nhiệm vụ quản lí toàn bộ việc sử dụng và khai thác các dữ liệu, thì các đối tượng OPC-Group có chức năng tổ chức các phần tử dữ liệu (*items*) thành từng nhóm để tiện cho việc truy nhập. Thông thường, mỗi item ứng với một biến trong một quá trình kỹ thuật hay trong một thiết bị điều khiển.

<!-- PAGE pdf=267 book=252 -->
Chuẩn OPC hiện nay qui định hai kiểu giao diện là *Custom Interfaces* (OPC Taskforce, 1998b) và *Automation Interface* (OPC Taskforce, 1998c)$^{10}$. Kiểu thứ nhất bao gồm một số giao diện theo mô hình COM thuần túy, còn kiểu thứ hai dựa trên công nghệ mở rộng *OLE-Automation*. Sự khác nhau giữa hai kiểu giao diện này không những nằm ở mô hình đối tượng, ở các ngôn ngữ lập trình hỗ trợ mà cũng còn ở tính năng, hiệu suất sử dụng.

#### OPC Custom Interfaces

Giống như các đối tượng COM khác, hai loại đối tượng thành phần quan trọng nhất của OPC là OPC-Server và OPC-Group cung cấp các dịch vụ qua các giao diện của chúng, được gọi là *OPC Custom Interfaces*, như được minh họa trên *Hình 5.3*. Tham khảo (OPC Taskforce, 1988b) để tìm hiểu ý nghĩa cụ thể của từng giao diện. Chính vì những giao diện này chỉ là các giao diện theo mô hình COM thuần túy, việc lập trình với chúng đòi hỏi một ngôn ngữ biên dịch. Trong thực tế, C++ là ngôn ngữ chiếm ưu thế tuyệt đối phục vụ mục đích này. Bên cạnh đó, các công cụ khác nhau cũng cung cấp một số phần mềm khung (*frameworks*) thích hợp để hỗ trợ người lập trình.

> **[HÌNH VẼ - Hình 5.3: OPC Custom Interfaces]**
> - **Loại hình:** Sơ đồ đối tượng COM (ký hiệu giao diện dạng "lollipop" – vòng tròn nối vào khối đối tượng).
> - **Các thành phần & nhãn chữ trong hình:**
>   - Đối tượng bên trái: `OPC Server`, phía trên có giao diện `IUnknown`. Các giao diện bên trái (từ trên xuống):
>     - `IOPCCommon`
>     - `IOPCServer`
>     - `IOPCItemProperties`
>     - `[IOPCServerPublicGroups]`
>     - `[IOPCBrowseServerAddressSpace]`
>     - `[IPersistFile]`
>     - `IConnectionPointContainer`
>   - Đối tượng bên phải: `OPC Group`, phía trên có giao diện `IUnknown`. Các giao diện bên trái (từ trên xuống):
>     - `IOPCItemMgt`
>     - `IOPCGroupStateMgt`
>     - `[IOPCPublicGroupStateMgt]`
>     - `IOPCSyncIO`
>     - `IOPCAsyncIO2`
>     - `IConnectionPointContainer`
> - **Kết nối, thứ tự & ý nghĩa kỹ thuật:** Mỗi vòng tròn biểu diễn một giao diện COM mà đối tượng cung cấp; cả OPC Server và OPC Group đều có giao diện cơ sở IUnknown. Các giao diện đặt trong ngoặc vuông `[...]` là các giao diện tùy chọn (không bắt buộc). Cả hai đối tượng đều có IConnectionPointContainer (phục vụ cơ chế callback/sự kiện).

Sử dụng *OPC Custom Interfaces* cho phép truy nhập dữ liệu với hiệu suất cao nhất. Tuy nhiên, nhược điểm thứ nhất ở đây là đòi hỏi người sử dụng phải hiểu rõ về lập trình với COM/DCOM. Nhược điểm tiếp theo là sự cứng nhắc của mã chương trình, nếu ta dùng nó trực tiếp trong ứng dụng

---

$^{10}$ Lưu ý khái niệm "Automation" được dùng ở đây hoàn toàn không có liên quan tới kỹ thuật tự động hóa.

<!-- PAGE pdf=268 book=253 -->
điều khiển. Thay đổi một chi tiết nhỏ (tên máy tính điều khiển, số lượng biến vào/ra,...) cũng đòi hỏi phải biên dịch lại toàn bộ chương trình ứng dụng. Rõ ràng, để khắc phục hai vấn đề nêu trên, tức là giảm nhẹ độ phức tạp cho người lập trình và nâng cao tính năng sử dụng lại, cần phải tạo ra một lớp phần mềm dưới dạng một thư viện đối tượng nằm trên OPC. *OPC Automation Interface* chính là một thư viện đối tượng như vậy.

#### OPC Automation Interface

Giống như đối với các đối tượng *OLE-Automation* khác, việc sử dụng các đối tượng của *OPC Automation Interface* được đơn giản hóa nhiều. Cụ thể, nhiều thủ tục phức tạp trong lập trình với COM được loại bỏ. Người lập trình không cần hiểu biết sâu sắc về COM cũng như C++, mà chỉ cần sử dụng thành thạo một công cụ tạo dựng ứng dụng RAD (*rapid application development*) như Visual Basic.

Mặt trái của vấn đề lại là, sự đơn giản hóa của phương pháp này phải trả giá bằng sự hạn chế trong phạm vi chức năng, hiệu suất sử dụng và tốc độ trao đổi dữ liệu. Nhất là trong một giải pháp tự động hóa phân tán, có sự tham gia của các mạng truyền thông công nghiệp, thì hai điểm yếu nói sau trở nên rất đáng quan tâm. Tốc độ trao đổi dữ liệu có thể giảm tới 3-4 lần so với dùng *Custom Interfaces*. Đối với các ứng dụng có yêu cầu cao về thời gian, phương pháp sử dụng *OPC Automation Interface* rõ ràng không thích hợp.

#### OPC và các công cụ phần mềm chuyên dụng

Trong thực tế, có một cách sử dụng thứ ba, đơn giản và thuận tiện hơn nhiều so với hai cách trên là thông qua các công cụ phần mềm chuyên dụng. Có thể nói, bất cứ một công cụ SCADA hiện đại nào, bất cứ một hệ DCS hiện đại nào cũng hỗ trợ giao diện OPC. Sử dụng các công cụ này, người tích hợp hệ thống chỉ cần đăng ký các OPC –Server đi kèm thiết bị với hệ điều hành, sau đó khai báo bằng cách dò tìm trong mạng hoặc trên một trạm máy tính tên của Server với công cụ phần mềm. Việc còn lại là sử dụng các nhãn (*tag name*) giống như các nhãn khác quen thuộc trong hệ SCADA hoặc DCS.

## 5.4 Ghi chú và tài liệu tham khảo

Về các chuẩn giao tiếp công nghiệp liên quan tới vấn đề tích hợp hệ thống sử dụng mạng truyền thông công nghiệp cũng có rất nhiều tài liệu

<!-- PAGE pdf=269 book=254 -->
khác nhau, dưới dạng sách hoặc thông tin trên Internet, trong tài liệu hướng dẫn sử dụng phần mềm.

#### Tài liệu tham khảo

- [1] Siemens: SIMATIC NET - Industrial Communication Networks. Siemens AG 1998.
- [2] SISCO: *Overview and Introduction to the Manufacturing Message Specification (MMS)*. Revision 2, SISCO Inc., 1995.
- [3] Microsoft Corporation, *DCOM Technical Overview*, Microsoft Corporation, 1997.
- [4] OPC Taskforce, *OLE for Process Control - Data Access Specification*, Version 2.0A, 1998, www.opcfoundation.org.
- [5] Hoàng M. Sơn: "Điều khiển phân tán", *Tự động hóa ngày nay*, số 2, 1999.
- [6] Hoàng M. Sơn, Peter Rieger: *Komponentenbasierte Automatisierungs-software*. NXB Hanser-Verlag, 1999.

<!-- PAGE pdf=270 book=255 -->
# Danh mục thuật ngữ

- AFP (Alternate Flanks Pulse), 79, 209
- AS-i (Actuator Sensor Interface), 203
- AWG (American Wire Gauge), 105
- Bảo toàn dữ liệu, 67
- Bảo toàn khối, 71
- Bit Stuffing, 75
- Bridge, 128
- Bus hệ thống, 7
- Bus thiết bị, 6
- Bus trường, 6
- CAN (Controller Area Network), 161, 173
- Cáp quang, 107
- Cấu trúc bus, 27
- Cấu trúc cây, 32, 33
- Cấu trúc hình sao, 31, 32
- Cấu trúc mạch vòng, 29
- Cấu trúc mạng, 26
- Communication processor, 115
- CRC (Cyclic Redundancy Check), 187, 190
- CSMA/CA (Carrier Sense Multiple Access with Collision Avoidance), 65
- CSMA/CD (Carrier Sense Multiple Access with Collision Detection), 62
- Chế độ truyền tải, 20
- Chuẩn truyền dẫn, 81
- Daisy-chain, 27
- DCE (Data Communication Equipment), 81
- DeviceNet, 174
- Dịch vụ truyền thông, 33
- DNS (Domain Name Service), 48
- DTE (Data Terminal Equipment), 81
- Đôi dây xoắn (Twisted Pair), 104
- Đồng tải nguồn, 77
- FDDI (Fibre Distributed Data Interface), 30
- FDL (Fieldbus Data Link), 136, 140
- FMS (Fieldbus Message Specification), 51, 136, 144, 213, 219
- FSK (Frequency Shift Keying), 80
- FTP (File Transfer Protocol), 36, 48
- Gateway, 130
- Giao thức, 35
- HDLC (High Level Data-link Control), 36
- Hiệu suất sử dụng đường truyền, 55
- Hiệu suất truyền dữ liệu, 69, 70
- IEC 1158-2, 98
- IEC 61131-5, 246
- Interbus-S, 193
- Kiến trúc giao thức, 33, 39, 48, 135, 158, 161, 193, 194, 204, 212, 213, 224, 234, 235
- Khoảng cách Hamming, 68
- Liên kết, 26
- Liên kết điểm-điểm (point-to-point), 26
- Liên kết điểm-nhiều điểm (multi-drop), 26
- Liên kết nhiều điểm (multipoint), 27
- LLC (Logical Link Control), 45
- Mã hóa bit, 76

<!-- PAGE pdf=271 book=256 -->
- MAC (Medium Access Control), 45
- Manchester, 79
- MAP (Manufactoring Automation Protocol), 50
- MMS (Manufactoring Message Specification), 36, 50, 125, 144
- Modbus, 182
- Modbus Plus, 190
- Module giao diện mạng, 115
- Mô hình lớp, 38
- MPS (Manufactoring Periodic/aperiodic Services), 51
- MTBF (Mean Time Between Failures), 68
- Multi-Master, 61, 62, 139, 140, 144, 151
- NRZ (Non-Return To Zero), 78
- OPC (OLE for Process Control), 133, 249, 254
- OSI (Open System Interconnection), 39
- Parity bit, 67, 70
- PMS (Peripheral Message Specification), 51, 193, 201
- Polling (hỏi tuần tự), 57, 141, 153, 172, 207, 250
- Process Field Bus (PROFIBUS), 134
- PROFIBUS-DP, 150
- PROFIBUS-FMS, 144
- PROFIBUS-PA, 157
- Protocol (giao thức), 35
- Phương thức truyền dẫn tín hiệu, 82
- RAC (Remote Access Control), 51
- Repeater, 33, 127, 206
- Router, 129
- RS-232, 86
- RS-422, 90
- RS-485, 91
- RZ (Return to Zero), 79
- SMTP (Simple Mail Transfer Protocol), 48
- SNMP (Simple Network Management Protocol), 48
- STP (Shielded Twisted Pair), 104, 105
- TCP/IP (Transmission Control Protocol/Internet Protocol), 48
- TDMA (Time Division Multiple Access), 59, 196
- Tỉ lệ bit lỗi, 67
- Tỉ lệ lỗi còn lại, 68
- Tính năng thời gian thực, 19
- Token Bus, 60
- Token Passing, 60
- Token Ring, 60
- Topology, 26
- Thông tin đồng bộ nhịp, 77
- Thời gian đáp ứng tối đa, 55
- Trở đầu cuối, 85
- Trunk-line/drop-line, 27
- Truy nhập bus, 54
- Truyền bit song song, 21
- Truyền dẫn chênh lệch đối xứng, 83
- Truyền dẫn không đối xứng, 82
- Truyền đồng bộ, 22
- Truyền hai chiều gián đoạn (half-duplex), 23
- Truyền hai chiều toàn phần (duplex), 24
- Truyền không đồng bộ, 22
- Truyền một chiều (simplex), 23
- Truyền tải dải cơ sở, 20, 24
- Truyền tải dải mang, 24
- Truyền tải dải rộng, 25
- UART (Universal Asynchronous Receiver/Transmitter), 37, 113
- UDP (User Data Protocol), 49
- UTP (Unshielded Twisted Pair), 104, 105
- Vô tuyến, 111
- Xử lý giao thức, 35, 38
