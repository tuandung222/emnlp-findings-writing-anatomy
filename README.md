# Giải phẫu cách viết một paper EMNLP Findings

Repo này phân tích cách viết của **một** paper EMNLP Findings, từ tên bài tới phụ lục, để tìm hiểu vì sao bài dễ đọc. Phần lớn dành cho **abstract** và **introduction**.

Paper: [EDWARD-NMT](https://arxiv.org/abs/2610.32115) (Edward Nguyen và cộng sự, EMNLP 2026 Findings).

**Đọc bản web:** https://tuandung222.github.io/emnlp-findings-writing-anatomy/

## Tóm tắt

Cả bài xoay quanh một ý chính: MoE thường cố định bộ nhớ và lượng tính toán, bài này cho cả hai thay đổi được, rồi thêm một loss để các mạng con cắt ra vẫn dịch tốt.

## Nội dung

| Trang | Nội dung |
|---|---|
| [Abstract](docs/abstract.md) | Bảy câu, từng câu một |
| [Introduction](docs/introduction.md) | Bốn đoạn và ba đóng góp, từng câu một |
| [Tám đặc điểm](docs/ly-do.md) | Vì sao bài dễ đọc, kèm số đo so với 13 paper đoạt giải |
| [Cách nhắc lại ý chính](docs/y-chinh.md) | Ý chính được nhắc lại ra sao qua cả bài |
| [Các phần khác](docs/than-bai.md) | Related work, phương pháp, hình, kết quả, kết luận, phụ lục |
| [Điểm cần cải thiện](docs/cho-vuong.md) | Chỗ không nên bắt chước, kèm gợi ý sửa |
| [Khung viết](docs/khung.md) | Khung abstract và introduction, có ví dụ |

## Chạy trên máy

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve
```

Đo lại số liệu: `python3 scripts/measure.py`.

## Bản quyền

Phần phân tích: [CC BY 4.0](LICENSE). Paper gốc thuộc về các tác giả, cũng theo CC BY 4.0. Chi tiết: [Nguồn và bản quyền](docs/nguon.md). Trang này độc lập với nhóm tác giả.
