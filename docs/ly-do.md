# Tám lý do dễ đọc

Mỗi mục trả lời ba câu: tác giả làm gì, vì sao nó giúp người đọc, và bỏ nó đi thì sao.

## 1. Vấn đề và lời giải soi gương nhau { #ly-do-1 }

Đoạn 2 của introduction nêu **bộ nhớ** rồi **tính toán**. Đoạn 3 giải **bộ nhớ** rồi **tính toán**. Cùng số lượng, cùng thứ tự, cùng từ khóa.

**Vì sao giúp:** đọc xong đoạn 2, trong đầu người đọc có hai ô trống. Đoạn 3 lần lượt điền vào từng ô. Không phải tự hỏi "cái này để giải quyết cái nào?".

**Bỏ đi thì sao:** nếu đoạn 3 kể định tuyến trước rồi mới tới co giãn, nội dung không đổi, nhưng người đọc phải tự đối chiếu ngược.

Thứ tự này được giữ gần như suốt bài. Tôi chỉ thấy một chỗ đảo: cuối [mục 3.1](https://arxiv.org/html/2610.32115v1#S3.SS1.p3), khi nhắc lại hai hạn chế của MoE thường, bài nêu tính toán trước.

## 2. Tên phương pháp là mục lục { #ly-do-2 }

| Trong tên | Trong abstract | Trong introduction | Trong phương pháp |
|---|---|---|---|
| **E**lastic **D**imensions | A4 (i) | I3.2 | Mục 3.2 |
| **A**daptive **R**outing | A4 (ii) | I3.3 | Mục 3.3 |
| **D**ual-consistency | A4 (iii) | I3.4 | Mục 3.4 |

**Vì sao giúp:** nhớ tên là nhớ được cấu trúc. Đang đọc mục 3.3 mà quên mình ở đâu, chỉ cần nhìn lại cái tên.

**Bỏ đi thì sao:** một cái tên chỉ để kêu cho hay vẫn dùng được, nhưng người đọc phải học thuộc thêm một danh sách ba phần.

## 3. Mục đích đứng trước kỹ thuật { #ly-do-3 }

Ba câu trong introduction mở bằng *To [động từ]*, câu thứ tư là *Finally, to ensure*. Tính theo tỉ lệ câu mở thẳng bằng *To...*, bài này là 16%, còn 13 paper đoạt giải nằm trong khoảng 0-11%.

**Vì sao giúp:** thuật ngữ lạ chỉ đáng sợ khi người đọc chưa biết nó dùng để làm gì. Biết trước mục đích, họ có chỗ để đặt thuật ngữ vào.

**Bỏ đi thì sao:** đoạn 3 sẽ thành danh sách ba kỹ thuật. Người ngoài ngành bỏ cuộc ở chữ *Matryoshka*.

Bài dùng lại khuôn này trong phần phương pháp: trước hàm mất mát phụ, trước ước lượng gradient, trước chuyên gia dùng chung đều có một vế *To...*.

## 4. Đầu câu nào cũng có biển chỉ đường { #ly-do-4 }

*Despite, First, While, Second, Although, Consequently, To, To, To, Finally*: đó là từ đầu của cả 10 câu trong đoạn 2 và 3. Tính cả introduction là **58%** số câu. Cao nhất trong 13 paper đoạt giải là 41%.

**Vì sao giúp:** từ đầu câu cho biết câu này sẽ làm gì (thêm, phản lại, kết luận) trước khi đọc nội dung. Người đọc không phải đoán quan hệ giữa hai câu.

**Bỏ đi thì sao:** đoạn 2 sẽ là sáu nhận định đứng cạnh nhau. Vẫn đúng ngữ pháp, nhưng lập luận biến mất.

!!! warning "Đừng rắc từ nối bừa"
    Ở đây từ nối đúng vì quan hệ giữa các câu có thật: vấn đề, cách cũ, chỗ thiếu, hệ quả. Thêm *Furthermore* vào hai câu không liên quan thì chúng vẫn không liên quan. 58% cũng là mức rất cao. Nhiều bài hay chỉ khoảng 10-20%, vì họ nối câu bằng cách nhắc lại từ cũ.

## 5. Introduction không có câu nào quá 30 từ { #ly-do-5 }

Câu dài nhất của introduction là 30 từ. Trong 13 paper đoạt giải, câu dài nhất của mỗi bài từ **32 đến 57 từ**.

**Vì sao giúp:** câu của bài này không hề ngắn (trung bình 20 từ) và đầy thuật ngữ. Giữ mức trần khiến người đọc không bao giờ phải quay lại đầu câu.

**Khi buộc phải viết dài** thì câu được cắt sẵn. A4 dài 48 từ nhưng chia ba bằng (i), (ii), (iii). Câu kể dữ liệu ở mục 4.1 còn dài hơn, cũng nhờ đánh số mà đọc được.

Phần phương pháp còn chặt hơn: trung bình 16 từ mỗi câu, hơn một phần ba số câu từ 12 từ trở xuống. Chỗ nào nhiều công thức thì câu văn ngắn lại.

--8<-- "theo-muc.md"

<small>Mỗi công thức, và mỗi cặp ngôn ngữ như En↔De, tính là một từ. Không tính trích dẫn và chú thích hình, bảng.</small>

## 6. Từ trái nghĩa làm hộ phần giải thích { #ly-do-6 }

| Nhóm từ cho cái cũ | Nhóm từ cho cái mới |
|---|---|
| *entire* pool | *sub-networks* |
| *rigid* | *elastic, adaptive* |
| *statically fixed, static* | *dynamically, dynamic* |
| *identical* compute budget | token tự chọn số chuyên gia |

**Vì sao giúp:** người đọc *cảm* được lời giải khớp với vấn đề trước khi hiểu kỹ thuật. Cứng thì làm mềm, cố định thì cho thay đổi.

**Bỏ đi thì sao:** nếu vấn đề được gọi là *inefficient* còn lời giải được gọi là *novel*, hai bên không còn dính vào nhau.

Mặt trái: *dynamic* và *dynamically* xuất hiện 23 lần trong cả bài. Đến mục 3 thì từ này đã bớt sức nặng.

## 7. Chặn sẵn câu hỏi "sao không dùng cách có sẵn?" { #ly-do-7 }

Ngay sau mỗi vấn đề là một câu nói về cách giải đã có và chỗ thiếu của nó (I2.3, I2.5). Related work làm lại việc đó chi tiết hơn: cả bốn đoạn đều bắt đầu từ công trình khác và kết thúc ở phần của bài này.

**Vì sao giúp:** người đọc trong ngành luôn nghĩ ngay tới cách có sẵn. Không trả lời thì họ mang câu hỏi đó đi suốt phần sau và không tập trung được.

**Bỏ đi thì sao:** đoạn 2 chỉ còn hai lời than. Người phản biện sẽ viết hộ phần còn thiếu.

## 8. Lặp có chủ đích, mỗi lần thêm một lớp { #ly-do-8 }

Câu chuyện *bộ nhớ, tính toán, chất lượng* xuất hiện ở tên bài, abstract, introduction, related work, phương pháp, kết quả và kết luận. Mỗi lần sâu hơn lần trước một bậc.

**Vì sao giúp:** lần đầu người đọc nghe tên, lần hai hiểu vì sao cần, lần ba mới gặp công thức. Tới lúc khó nhất thì ý chính đã quen.

**Ranh giới với lặp thừa:** lặp có ích khi lần sau *thêm* điều gì đó. I4.1 lặp lại A5 mà không thêm gì, nên đó là lặp thừa.

Xem từng lớp ở [Sợi chỉ xuyên suốt](soi-chi.md).

## 13 paper đoạt giải là những bài nào? { #muoi-ba-paper }

Đây là 13 bài đã phân tích ở [repo trước](https://tuandung222.github.io/paper-opening-anatomy/), đều được trao giải hoặc vào danh sách vinh danh năm 2025-2026. Ở trang này, chúng chỉ làm **mốc so sánh**: nói "câu dài nhất 30 từ" thì khó biết là ngắn hay dài, đặt cạnh 13 bài này mới rõ.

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

Bấm tên gọi tắt để xem bài phân tích, bấm tên paper để xem bản gốc trên arXiv. 13 bài này không đại diện cho mọi paper hay, và giải thưởng trao cho nghiên cứu chứ không trao cho câu văn.

## Bảng số { #bang-so }

--8<-- "so-13.md"

- **Từ chỉ đường:** câu mở bằng *First, However, While, Although, Despite, Consequently, To..., Finally* và các từ tương tự.
- **Từ khen:** câu có *novel, seamless, robust, crucial, significant, highly, strong, powerful, superior, high-performing, state-of-the-art* và các từ tương tự, kể cả khi khen công trình khác.
- Introduction của EDWARD-NMT chỉ có 19 câu, nên mỗi câu ứng với khoảng 5%. Đừng đọc chênh lệch vài phần trăm như một khác biệt thật.
- Danh sách từ đầy đủ và cách tách câu nằm trong `scripts/measure.py`.
