# Cách nhắc lại ý chính

Bài có ba ý chính: **bộ nhớ**, **tính toán**, **chất lượng của mạng con**. Trang này ghi lại từng ý được nhắc ở đâu và mỗi lần có thêm thông tin gì.

## Bộ nhớ

| Vị trí | Thông tin mới |
|---|---|
| Tên bài | Có kích thước co giãn được (*Elastic Dimensions*) |
| [A2](abstract.md#a2) | Vấn đề: phải giữ toàn bộ expert trong bộ nhớ |
| [A4 (i)](abstract.md#a4) | Lời giải: kích thước co giãn kiểu Matryoshka |
| [I2.2-I2.3](introduction.md#i2) | Vì sao adapter chưa đủ |
| [I3.2](introduction.md#i3) | Co giãn ở kích thước của expert, để cắt được các mạng con dùng chung trọng số |
| [Mục 3.1](https://arxiv.org/html/2610.32115v1#S3.SS1.p3) | Vấn đề viết bằng ký hiệu: bộ nhớ tăng theo số expert nhân với kích thước của expert |
| [Mục 3.2](https://arxiv.org/html/2610.32115v1#S3.SS2) | Cơ chế: chỉ giữ một số thành phần đầu, rồi nhân hệ số để bù độ lớn |
| [Bảng 1](https://arxiv.org/html/2610.32115v1#S4.T1) | Bốn cỡ, từ 67-74M tới 287-294M tham số |
| [Kết luận](https://arxiv.org/html/2610.32115v1#S6) | Bộ nhớ và tính toán được tách khỏi nhau |

## Tính toán

| Vị trí | Thông tin mới |
|---|---|
| Tên bài | Có cách định tuyến thích ứng (*Adaptive Routing*) |
| [A2](abstract.md#a2) | Vấn đề: lượng tính cho mỗi token bị cố định |
| [A4 (ii)](abstract.md#a4) | Lời giải: ngưỡng học được, mỗi token tự quyết định số expert |
| [I2.4-I2.5](introduction.md#i2) | Token dễ và token khó tốn như nhau; vì sao Neural Architecture Search chưa đủ |
| [I3.3](introduction.md#i3) | Router sigmoid thay cho top-k |
| [Mục 3.3](https://arxiv.org/html/2610.32115v1#S3.SS3) | Công thức của ngưỡng, cách truyền gradient, cách giữ độ thưa |
| [Bảng 5](https://arxiv.org/html/2610.32115v1#S5.T5) | Trung bình 1,34 tới 1,70 expert cho mỗi token |
| [Kết luận](https://arxiv.org/html/2610.32115v1#S6) | Nhắc lại cùng câu với bộ nhớ |

## Chất lượng của mạng con

| Vị trí | Thông tin mới |
|---|---|
| Tên bài | *Dual-consistency* |
| [A4 (iii)](abstract.md#a4) | Có một loss giúp mạng con tốt hơn |
| [I3.4](introduction.md#i3) | Vì sao cần: mạng bị cắt nhiều mà không fine-tune lại |
| [Mục 3.4](https://arxiv.org/html/2610.32115v1#S3.SS4) | Mỗi bước huấn luyện lấy hai cỡ và kéo dự đoán của chúng lại gần nhau |
| [Bảng 8](https://arxiv.org/html/2610.32115v1#S5.T8) | So sánh với các loss khác |
| [Kết luận](https://arxiv.org/html/2610.32115v1#S6) | Nhắc lại vai trò giữ chất lượng |

## Câu "train once, deploy anywhere"

Câu này có ở abstract, introduction (hai lần), cuối mục 3.6 và kết luận. Ý "một checkpoint" hoặc "một lần huấn luyện" còn xuất hiện ở phần thiết lập và phần kết quả.

Đây là cách nhắc lại mục tiêu chung bằng lời đơn giản. Ở cuối mục 3.6, câu này đứng ngay sau phần công thức.

## Nhận xét

**Mức chi tiết tăng dần.** Với ý bộ nhớ và tính toán, bài đi từ tên, vấn đề, lời giải bằng lời, rồi mới tới công thức và số liệu.

**DASE không được nhắc tới từ đầu.** Expert dùng chung theo hướng dịch (DASE) có một đoạn ở related work, có mục riêng và bảng kết quả riêng, nhưng không có trong tên bài, abstract hay introduction. Xem thêm ở [Điểm cần cải thiện](cho-vuong.md#ba-hay-bon).

## Áp dụng cho bài của bạn

1. Viết ra hai hoặc ba ý chính của bài, mỗi ý một từ.
2. Tìm từng ý trong tên bài, abstract, introduction, phương pháp, kết quả, kết luận.
3. Ý nào thiếu ở abstract hoặc introduction thì cân nhắc bổ sung.
4. Chỗ nào nhắc lại mà không thêm thông tin thì cân nhắc cắt.
5. Kiểm tra thứ tự các ý có giống nhau giữa các phần không.
