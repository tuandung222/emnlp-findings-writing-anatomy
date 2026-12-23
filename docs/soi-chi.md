# Sợi chỉ xuyên suốt

Bài này có ba sợi chỉ: **bộ nhớ**, **tính toán**, **chất lượng**. Trang này lần theo từng sợi từ tên bài tới kết luận, để thấy mỗi lần nhắc lại thì có thêm điều gì.

## Sợi 1: Bộ nhớ

| Chỗ | Người đọc biết thêm gì |
|---|---|
| Tên bài | Có thứ gì đó co giãn được (*Elastic Dimensions*) |
| [A2](abstract.md#a2) | Vấn đề: phải giữ cả bể chuyên gia trong bộ nhớ |
| [A4 (i)](abstract.md#a4) | Lời giải: chiều co giãn kiểu Matryoshka |
| [I2.2-I2.3](introduction.md#i2) | Vì sao adapter chưa đủ |
| [I3.2](introduction.md#i3) | Co giãn ở đâu (chiều của chuyên gia), để làm gì (cắt mạng con dùng chung trọng số) |
| [Mục 3.1](https://arxiv.org/html/2610.32115v1#S3.SS1.p3) | Vấn đề viết lại bằng ký hiệu: bộ nhớ tăng theo số chuyên gia nhân bề rộng |
| [Mục 3.2](https://arxiv.org/html/2610.32115v1#S3.SS2) | Cơ chế: chỉ giữ một số thành phần đầu, rồi bù lại độ lớn |
| [Bảng 1](https://arxiv.org/html/2610.32115v1#S4.T1) | Con số: bốn cỡ, từ 67-74M tới 287-294M tham số |
| [Kết luận](https://arxiv.org/html/2610.32115v1#S6) | Gọi lại bằng một cụm: tách bộ nhớ khỏi tính toán |

## Sợi 2: Tính toán

| Chỗ | Người đọc biết thêm gì |
|---|---|
| Tên bài | Có thứ gì đó biết thích ứng (*Adaptive Routing*) |
| [A2](abstract.md#a2) | Vấn đề: lượng tính cho mỗi token bị cố định |
| [A4 (ii)](abstract.md#a4) | Lời giải: ngưỡng học được, mỗi token tự chọn số chuyên gia |
| [I2.4-I2.5](introduction.md#i2) | Vì sao cố định là dở: token dễ và khó tốn như nhau |
| [I3.3](introduction.md#i3) | Thay cái gì bằng cái gì |
| [Mục 3.3](https://arxiv.org/html/2610.32115v1#S3.SS3) | Công thức ngưỡng, cách truyền gradient, cách giữ độ thưa |
| [Bảng 5](https://arxiv.org/html/2610.32115v1#S5.T5) | Con số: trung bình 1,34 tới 1,70 chuyên gia mỗi token |
| [Kết luận](https://arxiv.org/html/2610.32115v1#S6) | Gọi lại cùng cụm với sợi 1 |

## Sợi 3: Chất lượng của mạng con

| Chỗ | Người đọc biết thêm gì |
|---|---|
| Tên bài | *Dual-consistency* |
| [A4 (iii)](abstract.md#a4) | Có một mục tiêu huấn luyện giúp mạng con tốt hơn |
| [I3.4](introduction.md#i3) | Vì sao cần: mạng bị cắt mạnh mà không tinh chỉnh lại |
| [Mục 3.4](https://arxiv.org/html/2610.32115v1#S3.SS4) | Mỗi bước lấy hai cỡ, kéo dự đoán của chúng lại gần nhau |
| [Bảng 8](https://arxiv.org/html/2610.32115v1#S5.T8) | So với các hàm mất mát khác |
| [Kết luận](https://arxiv.org/html/2610.32115v1#S6) | Nhắc lại vai trò giữ chất lượng |

## Khẩu hiệu đi kèm

*Train once, deploy anywhere* có mặt ở abstract, introduction (hai lần), cuối mục 3.6 và kết luận. Ý "một checkpoint, một lần huấn luyện" thì còn xuất hiện thêm ở phần thiết lập và kết quả.

Nó làm việc của một điệp khúc. Sau mỗi đoạn kỹ thuật dài, câu này nhắc người đọc: tất cả những thứ vừa rồi là để *huấn luyện một lần, dùng ở đâu cũng được*.

## Điều rút ra

**Thứ tự tăng dần của độ khó.** Mỗi sợi đi theo bậc thang: tên → vấn đề → lời giải bằng lời → cơ chế → công thức → con số. Không sợi nào nhảy thẳng từ tên tới công thức.

**Ba sợi luôn đi cùng nhau.** Bài không kể xong sợi 1 rồi mới sang sợi 2. Mỗi phần của bài đều chạm cả ba, nên đọc riêng phần nào cũng thấy được toàn cảnh.

**Có một sợi thứ tư bị bỏ quên.** Chuyên gia dùng chung theo hướng dịch (DASE) là một phần của kiến trúc, có mục riêng, có bảng riêng, nhưng không có trong tên bài, abstract hay introduction. Người đọc gặp nó khá đột ngột. [Xem thêm](cho-vuong.md#ba-hay-bon).

## Cách tự kiểm tra bài của bạn

1. Viết ra hai hoặc ba sợi chỉ của bài, mỗi sợi một từ.
2. Với mỗi sợi, tìm nó trong tên bài, abstract, introduction, phương pháp, kết quả, kết luận.
3. Chỗ nào trống thì hỏi: người đọc có bị hẫng không?
4. Chỗ nào nhắc lại mà không thêm gì thì cắt.
5. Xem thứ tự các sợi có giống nhau ở mọi phần không.
