# Tám đặc điểm giúp bài dễ đọc

Với mỗi đặc điểm, trang này nói tác giả làm gì, vì sao cách đó có ích, và khi nào nên cẩn thận. Phần "vì sao" là cách lý giải của trang này.

## 1. Mỗi vấn đề có một lời giải tương ứng { #ly-do-1 }

Đoạn 2 của introduction nêu vấn đề **bộ nhớ** rồi tới **tính toán**. Đoạn 3 giải **bộ nhớ** rồi tới **tính toán**, và dùng lại các từ *bottlenecks*, *rigid*. Sau đó mới tới phần thứ ba, là loss giữ chất lượng.

Đọc tới lời giải nào cũng biết nó dành cho vấn đề nào. Nếu đoạn 3 nói về router trước, nội dung vẫn đủ nhưng người đọc phải tự ghép lại.

Thứ tự này được giữ ở tên bài, abstract, introduction và các mục phương pháp, trừ cuối [mục 3.1](https://arxiv.org/html/2610.32115v1#S3.SS1.p3). Phần kết quả và ablation thì sắp xếp theo cách khác.

## 2. Tên phương pháp nêu đủ ba phần chính { #ly-do-2 }

| Trong tên | Trong abstract | Trong introduction | Trong phương pháp |
|---|---|---|---|
| **E**lastic **D**imensions | A4 (i) | I3.2 | Mục 3.2 |
| **A**daptive **R**outing | A4 (ii) | I3.3 | Mục 3.3 |
| **D**ual-consistency | A4 (iii) | I3.4 | Mục 3.4 |

Nhớ được tên là nhớ được ba phần chính và thứ tự của chúng. Nhiều tên viết tắt chỉ để dễ gọi, không có tác dụng này.

## 3. Nêu mục đích trước, kỹ thuật sau { #ly-do-3 }

Trong đoạn 3 của introduction, ba câu mở bằng *To [động từ]* và câu thứ tư mở bằng *Finally, to ensure*. Tính trên cả introduction, tỉ lệ câu mở bằng *To...* là 16%. Ở 13 paper đoạt giải, tỉ lệ này từ 0% đến 11%.

Cách viết này hợp với bài có nhiều thuật ngữ, vì người đọc biết lý do trước khi gặp tên kỹ thuật.

Phần phương pháp cũng có nhiều câu như vậy, chẳng hạn khi giới thiệu loss phụ cho router, cách truyền gradient, và cách điều chỉnh expert dùng chung theo hướng dịch.

## 4. Dùng từ nối ở đầu câu { #ly-do-4 }

Mười câu của đoạn 2 và 3 lần lượt mở bằng *Despite, First, While, Second, Although, Consequently, To, To, To, Finally*. Tính cả introduction, **58%** số câu mở bằng từ nối kiểu này. Trong 13 paper đoạt giải, bài cao nhất là 41%.

Từ nối cho biết câu sắp tới bổ sung, phản biện hay kết luận.

!!! warning "Khi nào nên cẩn thận"
    Từ nối chỉ có ích khi quan hệ giữa hai câu có thật. Thêm *Furthermore* vào giữa hai câu không liên quan thì chúng vẫn không liên quan. Mức 58% cũng rất cao: hơn một nửa trong 13 paper đoạt giải ở dưới 20%.

## 5. Tránh câu quá dài trong introduction { #ly-do-5 }

Câu dài nhất trong introduction là **30 từ**. Ở 13 paper đoạt giải, con số này từ **32 đến 56 từ**. Câu của EDWARD-NMT không ngắn (trung bình 20 từ), nhưng độ dài khá đều và không có câu nào quá dài.

Khi cần viết dài, bài đánh số các phần trong câu. A4 dài 48 từ, chia thành (i), (ii), (iii). Câu liệt kê dữ liệu ở mục 4.1 dài hơn nữa và cũng được đánh số.

Phần phương pháp có câu ngắn hơn: trung bình 16 từ, và 39% số câu từ 12 từ trở xuống. Một phần là do công thức đứng riêng dòng cắt câu thành nhiều đoạn, nên con số này không so trực tiếp được với các phần ít công thức.

--8<-- "theo-muc.md"

<small>Mỗi công thức, và mỗi cặp ngôn ngữ như En↔De, tính là một từ. Không tính trích dẫn và chú thích hình, bảng.</small>

## 6. Dùng các cặp từ trái nghĩa { #ly-do-6 }

| Khi nói về cách cũ | Khi nói về cách mới |
|---|---|
| *entire* expert pool | *sub-networks* |
| *rigid* | *elastic, adaptive* |
| *statically fixed, static* | *dynamically, dynamic* |
| *identical* compute budget | mỗi token tự quyết định số expert |

Các cặp từ này cho thấy lời giải thay đổi đúng chỗ đang bị cố định. Nếu vấn đề được gọi là *inefficient* còn lời giải được gọi là *novel* thì mối liên hệ đó không hiện ra.

Mặt trái là lặp nhiều: *dynamic* và *dynamically* xuất hiện 23 lần trong cả bài, chưa tính tiêu đề và chú thích.

## 7. Nêu hạn chế của các cách đã có { #ly-do-7 }

Ngay sau mỗi vấn đề là một câu về cách đã có và hạn chế của nó (I2.3, I2.5). Related work làm việc này chi tiết hơn: cả bốn đoạn đều bắt đầu từ công trình khác và kết thúc ở phần của bài này.

Người trong ngành đọc tới vấn đề bộ nhớ có thể nghĩ ngay tới adapter. Nêu sớm hạn chế của adapter giúp trả lời ngay câu hỏi đó.

## 8. Nhắc lại ý chính và bổ sung chi tiết { #ly-do-8 }

Ba ý *bộ nhớ, tính toán, chất lượng của mạng con* có ở tên bài, abstract, introduction, related work, phương pháp, kết quả và kết luận. Tên bài chỉ nêu tên kỹ thuật, introduction giải thích vì sao cần, phần phương pháp mới đưa công thức.

Không phải lần lặp nào cũng có ích. I4.1 nhắc lại A5 và chỉ thêm trích dẫn.

Trang [Cách nhắc lại ý chính](y-chinh.md) liệt kê từng lần nhắc lại và thông tin được thêm.

## Danh sách 13 paper so sánh { #muoi-ba-paper }

Đây là 13 bài đã phân tích ở [repo trước](https://tuandung222.github.io/paper-opening-anatomy/), đều được trao giải hoặc vào danh sách vinh danh năm 2025-2026. Ở trang này, chúng chỉ dùng làm **mốc so sánh**: chỉ nhìn con số 30 từ thì khó biết câu đó ngắn hay dài.

| Tên gọi tắt | Paper | Giải |
|---|---|---|
| [Safety Alignment](https://tuandung222.github.io/paper-opening-anatomy/papers/01-safety-alignment/) | [Safety Alignment Should Be Made More Than Just a Few Tokens Deep](https://arxiv.org/abs/2406.05946) | ICLR 2025, Outstanding Paper |
| [Does RL Really](https://tuandung222.github.io/paper-opening-anatomy/papers/02-rlvr/) | [Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?](https://arxiv.org/abs/2504.13837) | NeurIPS 2025, Best Paper Runner-up |
| [Flexibility Trap](https://tuandung222.github.io/paper-opening-anatomy/papers/03-flexibility-trap/) | [The Flexibility Trap: Rethinking the Value of Arbitrary Order in Diffusion Language Models](https://arxiv.org/abs/2601.15165) | ICML 2026, Outstanding Paper |
| [Lost in Conversation](https://tuandung222.github.io/paper-opening-anatomy/papers/04-lost-in-conversation/) | [LLMs Get Lost In Multi-Turn Conversation](https://arxiv.org/abs/2505.06120) | ICLR 2026, Outstanding Paper |
| [How much memorize](https://tuandung222.github.io/paper-opening-anatomy/papers/05-memorize/) | [How much do language models memorize?](https://arxiv.org/abs/2505.24832) | ICML 2026, Honorable Mention |
| [Evaluation Artifacts](https://tuandung222.github.io/paper-opening-anatomy/papers/06-evaluation-artifacts/) | [Are Evaluation Outcomes Artifacts of Design Choices? Lessons from Audit Studies of Generative AI Resume Screening](https://arxiv.org/abs/2612.15599) | NeurIPS 2026, Runner-up (Evaluations & Datasets) |
| [Roll the dice](https://tuandung222.github.io/paper-opening-anatomy/papers/07-roll-the-dice/) | [Roll the dice & look before you leap: Going beyond the creative limits of next-token prediction](https://arxiv.org/abs/2504.15266) | ICML 2025, Outstanding Paper |
| [VGGT](https://tuandung222.github.io/paper-opening-anatomy/papers/08-vggt/) | [VGGT: Visual Geometry Grounded Transformer](https://arxiv.org/abs/2503.11651) | CVPR 2025, Best Paper |
| [D4RT](https://tuandung222.github.io/paper-opening-anatomy/papers/09-d4rt/) | [Efficiently Reconstructing Dynamic Scenes One D4RT at a Time](https://arxiv.org/abs/2512.08924) | CVPR 2026, Best Paper |
| [Motion Attribution](https://tuandung222.github.io/paper-opening-anatomy/papers/10-motion-attribution/) | [Motion Attribution for Video Generation](https://arxiv.org/abs/2601.08828) | ICML 2026, Honorable Mention |
| [Why Diffusion](https://tuandung222.github.io/paper-opening-anatomy/papers/11-diffusion-memorize/) | [Why Diffusion Models Don't Memorize: The Role of Implicit Dynamical Regularization in Training](https://arxiv.org/abs/2505.17638) | NeurIPS 2025, Best Paper |
| [Superposition](https://tuandung222.github.io/paper-opening-anatomy/papers/12-superposition/) | [Superposition Yields Robust Neural Scaling](https://arxiv.org/abs/2505.10465) | NeurIPS 2025, Best Paper Runner-up |
| [1000 Layers](https://tuandung222.github.io/paper-opening-anatomy/papers/13-1000-layers/) | [1000 Layer Networks for Self-Supervised RL: Scaling Depth Can Enable New Goal-Reaching Capabilities](https://arxiv.org/abs/2503.14858) | NeurIPS 2025, Best Paper |

Bấm tên gọi tắt để xem bài phân tích, bấm tên paper để xem bản gốc trên arXiv. 13 bài này không đại diện cho mọi paper hay. Giải thưởng cũng được trao cho kết quả nghiên cứu, không phải cho cách viết.

## Bảng số liệu { #bang-so }

--8<-- "so-13.md"

- **Từ nối đầu câu:** câu mở bằng *First, However, While, Although, Despite, Consequently, To..., Finally* và các từ tương tự.
- **Từ khen:** câu có *novel, seamless, robust, crucial, significant, highly, strong, powerful, superior, high-performing, state-of-the-art* và các từ tương tự, kể cả khi khen công trình khác.
- Introduction của EDWARD-NMT chỉ có 19 câu, nên mỗi câu ứng với khoảng 5%. Vì vậy, chênh lệch vài phần trăm chưa nói lên điều gì. Thứ hạng về từ khen cũng thay đổi nếu dùng danh sách từ khác.
- Danh sách từ đầy đủ và cách tách câu nằm trong `scripts/measure.py`.
