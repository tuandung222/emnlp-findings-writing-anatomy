# Nguồn và bản quyền

## Paper được phân tích

**EDWARD-NMT: Elastic Dimensions With Adaptive Routing and Dual-consistency for Neural Machine Translation**

- **Tác giả:** Edward Nguyen, Thai Tran, Kiet Anh Hoang, Duy Hoang, Duy Vo, Khanh Le, Vu Le
- **Nơi đăng:** EMNLP 2026 (Findings), theo ghi chú của tác giả trên arXiv
- **Bản dùng để phân tích:** [arXiv:2610.32115v1](https://arxiv.org/abs/2610.32115v1), 23/10/2026
- **Giấy phép:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Trang này độc lập với các tác giả của paper. Họ không viết và cũng không duyệt nội dung ở đây.

## Quyền tác giả

| Nội dung | Tác giả |
|---|---|
| Abstract trích nguyên văn | Các tác giả EDWARD-NMT. Phần tô vàng do trang này thêm |
| Introduction, hình, bảng hiện ra khi bấm nút | Các tác giả EDWARD-NMT, arXiv phục vụ trực tiếp |
| Lời phân tích, bảng đối chiếu, biểu đồ | Trang này, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Câu gợi ý sửa, khung, ví dụ TIDE-Cache | Trang này tự viết. TIDE-Cache là ví dụ giả định, số liệu chỉ để minh họa |

## Số liệu của 13 paper so sánh

Số đo của 13 paper đoạt giải 2025-2026 lấy từ bản HTML trên arXiv. Repo này chỉ lưu số đo, không lưu nội dung. Danh sách, tác giả và giấy phép từng bài: [repo trước](https://tuandung222.github.io/paper-opening-anatomy/nguon/).

## Cách chạy lại phép đo

```bash
python3 scripts/measure.py
```

Lệnh này tải các bài từ arXiv rồi ghi lại `data/metrics.json` và các biểu đồ.
