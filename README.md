# Giải phẫu cách viết một paper EMNLP Findings

Vì sao một paper ở Findings lại dễ đọc, dễ hiểu đến vậy? Repo này phân tích cách viết của **một** paper, từ tên bài tới phụ lục, đào sâu nhất vào **abstract** và **introduction**.

Paper: [EDWARD-NMT](https://arxiv.org/abs/2610.32115) (Edward Nguyen và cộng sự, EMNLP 2026 Findings).

**Đọc bản web:** https://tuandung222.github.io/emnlp-findings-writing-anatomy/

## Câu trả lời ngắn

Tác giả chỉ kể một câu chuyện, theo một thứ tự, và kể lại nó ở mọi phần của bài: hai thứ đang bị cứng, làm mềm từng thứ, rồi thêm một thứ để giữ chất lượng.

## Nội dung

| Trang | Có gì |
|---|---|
| [Abstract](docs/abstract.md) | Bảy câu, từng câu một |
| [Introduction](docs/introduction.md) | Bốn đoạn và ba đóng góp, từng câu một |
| [Tám lý do dễ đọc](docs/ly-do.md) | Cơ chế, kèm số đo so với 13 paper đoạt giải |
| [Sợi chỉ xuyên suốt](docs/soi-chi.md) | Một ý được kể lại qua cả bài ra sao |
| [Phần thân bài](docs/than-bai.md) | Related work, phương pháp, hình, kết quả, kết luận, phụ lục |
| [Chỗ còn vướng](docs/cho-vuong.md) | Chỗ không nên bắt chước, kèm gợi ý sửa |
| [Khung rút ra](docs/khung.md) | Khung abstract và introduction, có ví dụ điền thử |

## Chạy trên máy

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve
```

Đo lại số liệu: `python3 scripts/measure.py`.

## Bản quyền

Phần phân tích: [CC BY 4.0](LICENSE). Paper gốc thuộc về các tác giả, cũng theo CC BY 4.0. Chi tiết: [Nguồn và bản quyền](docs/nguon.md). Trang này độc lập với nhóm tác giả.
