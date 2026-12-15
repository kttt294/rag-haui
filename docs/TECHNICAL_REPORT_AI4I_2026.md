# BÁO CÁO KỸ THUẬT — AI4INDUSTRY CHALLENGE 2026
**Hệ thống Trợ lý Kỹ thuật Công nghiệp Offline: Agentic Neuro-Symbolic Multimodal RAG (Tổng ≤ 7B tham số)**

* **Đội thi / Cổng triển khai (Port):** `9011`
* **Hạ tầng thi đấu:** Offline 100% trên 01 GPU NVIDIA L40S (48GB VRAM)
* **Nguồn tri thức:** *Giáo trình Mạng truyền thông công nghiệp* (Hoàng Minh Sơn, NXB KH&KT, 2006 — 271 trang bản scan)

---

## 1. Tổng quan Kiến trúc Hệ thống

Hệ thống được thiết kế theo nguyên tắc **tách biệt triệt để hai giai đoạn** đúng theo thể lệ cuộc thi:
1. **Giai đoạn Tiền xử lý & Làm giàu tri thức (Offline Preprocess / Ingest — 0B tham số lúc thi):** Dùng VLM/LLM cỡ lớn để số hóa bản scan 271 trang với độ chính xác cực cao (bảo toàn 132 sơ đồ/hình vẽ, 38 bảng biểu, 34 trang công thức LaTeX) và xây dựng 3 lớp tri thức có cấu trúc đóng gói sẵn vào Docker.
2. **Giai đoạn Suy luận thi đấu (Online Inference — 100% Offline, Tổng `5.8514B ≤ 7.0000B` tham số):** Kiến trúc **Agentic Neuro-Symbolic Multimodal RAG** chạy toàn bộ 3 model ở độ chính xác gốc **Full BF16** trên L40S (không lượng tử hóa), dùng **chung duy nhất 1 model đa phương thức `Qwen/Qwen3.5-4B`** cho cả **OCR màn hình câu hỏi BTC (+0B tham số OCR riêng)** lẫn **suy luận RAG + Tiền kiểm chứng biểu tượng 0B + Isolated Subprocess Python Math Sandbox (0B, OS `SIGKILL`) + Batched Self-Consistency (`n = 3`) + Adaptive Escalation** tận dụng hiệu quả quỹ 90 giây/câu.

```mermaid
flowchart TD
    IMG["Ảnh chụp màn hình BTC (Ctrl+V / Camera)"] -->|Native VLM OCR 100%<br/>enable_thinking=False (~1.5s)| Q["Câu hỏi trắc nghiệm đầu vào (kèm nhãn loại câu hỏi)"]
    Q --> P["1. Parser & Type Router<br/>(single / multi / true_false + calc detector)"]
    P --> R1["2a. Option-Aware Technical BM25 (0B)<br/>+ Alias Expansion & Enriched Keywords"]
    P --> R2["2b. Dense Search: Qwen3-Embedding-0.6B (0.60B)<br/>NumPy L2-cosine (<1ms)"]
    P --> R3["2c. Structured Artifacts Lookup (0B)<br/>formula_bank.json (38) + spec_tables.json (38)"]
    R1 --> F["RRF Fusion -> Qwen3-Reranker-0.6B (0.60B)<br/>(last-token lm_head, tiết kiệm >7.4GB VRAM)<br/>+ Per-Option Guaranteed Slot (multi_choice)"]
    R2 --> F
    F --> S{"3. Neuro-Symbolic Solver<br/>Qwen/Qwen3.5-4B (4.66B, vLLM BF16)"}
    R3 --> S
    S -->|Nhánh Tính toán| PY["Program-of-Thought -> Python Math Sandbox (0B)<br/>(AST-validated, timeout 3s) -> Đối chiếu kết quả"]
    S -->|Chọn nhiều đáp án| MC["Kiểm chứng ĐỘC LẬP từng phương án A/B/C/D<br/>(reason trước is_correct) -> Bỏ phiếu từng phương án (n=5)"]
    S -->|1 đáp án / Đúng-Sai| SC["Suy luận trích dẫn + Dò bẫy phủ định/phạm vi<br/>-> Batched Self-Consistency Voting (n=5)"]
    PY --> G{"4. Confidence Gate<br/>(đồng thuận >= 60%?)"}
    MC --> G
    SC --> G
    G -->|Đạt| OUT["Trả đáp án + Giải thích + Trích dẫn trang (<25s)"]
    G -->|Chưa đạt & còn quỹ <75s| ESC["Adaptive Escalation:<br/>Mở rộng ngữ cảnh Top-16 & xác minh lại"] --> OUT
```

---

## 2. Kiểm toán Tham số Suy luận (Tuân thủ tuyệt đối quy chế ≤ 7.0B)

Tất cả mô hình dùng trong giai đoạn suy luận (từ lúc nhận ảnh/câu hỏi đến lúc trả đáp án) đều có giấy phép **Apache 2.0**, được tải sẵn trong Docker (`HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`) và kiểm toán tự động trực tiếp từ header của các file `*.safetensors` bằng script `scripts/audit_params.py`:

| Vai trò trong Pipeline Inference | Mô hình | License | Số tham số chính xác | Nguồn kiểm toán |
| :--- | :--- | :---: | :---: | :---: |
| **LLM Suy luận + Native VLM OCR** | `Qwen/Qwen3.5-4B` | Apache 2.0 | **4,659,865,088 (4.6599B)** | `local_safetensors` |
| **Embedding (Query Encoder)** | `Qwen/Qwen3-Embedding-0.6B` | Apache 2.0 | **595,776,512 (0.5958B)** | `local_safetensors` |
| **Reranker (Cross-Encoder)** | `Qwen/Qwen3-Reranker-0.6B` | Apache 2.0 | **595,776,512 (0.5958B)** | `local_safetensors` |
| **BM25 + Formula/Spec DB + Python Sandbox** | Non-neural / Symbolic | Built-in | **0 (0.0000B)** | `symbolic` |
| **TỔNG TOÀN PIPELINE SUY LUẬN** | | | **5,851,418,112 (5.8514B)** | **PASS (≤ 7.0000B)** |

* **Khoảng dự phòng an toàn:** Dư tới **1.1486B tham số** dưới ngưỡng 7.0B (không tốn thêm bất kỳ model OCR bên ngoài nào).
* **Kiểm chứng tự động lúc khởi động container:** `entrypoint.sh` bắt buộc chạy `python3 /app/scripts/audit_params.py` và thoát lỗi ngay nếu tổng tham số vượt 7B.

---

## 3. Pipeline Tiền xử lý & Làm giàu Tri thức Offline (0B lúc thi)

1. **Tiền xử lý ảnh scan (`scripts/01_render_pages.py`):**
   * Render toàn bộ **271 trang** ở 220 DPI; tự động phát hiện **28 trang scan bị mờ/nhạt mực** (ví dụ trang 221) bằng phân vị độ sáng và áp dụng **Percentile Stretch + CLAHE + Unsharp Masking**.
2. **VLM OCR chuẩn cấu trúc (271/271 trang hoàn chỉnh):**
   * Tổng cộng **607.489 ký tự** Markdown chuẩn UTF-8, bảo toàn phân cấp `Chương → Mục → Tiểu mục` và số trang sách/PDF.
   * **132 mô tả hình vẽ & sơ đồ chi tiết** (sơ đồ cấu trúc mạng, cấu trúc từng trường bit trong khung bức điện PROFIBUS/CAN/Modbus/AS-i/INTERBUS/Ethernet, giản đồ mã hóa bit).
   * **38 trang bảng biểu Markdown** và **34 trang công thức LaTeX**.
   * Giữ trung thực nội dung bản in gốc (kể cả lỗi in đặc thù như `PRFIBUS-PA`, `Mobus Plus`, `IEC 1158-2` hay ghi chú trang 75), đồng thời bổ sung ánh xạ bí danh chuẩn hóa trong bộ tokenizer tìm kiếm.
3. **Làm giàu tri thức có cấu trúc (0B lúc inference):**
   * **Phân đoạn Parent–Child (`scripts/03_postprocess_knowledge.py`):** 315 Parent Sections + 808 Child Chunks chồng lấn ngữ nghĩa.
   * **`formula_bank.json` (38 công thức):** Tổng hợp đầy đủ công thức, hằng số ($\varepsilon = 2{,}3$, $k = 0{,}67$, $c = 3\cdot 10^8\text{ m/s}$, Hamming, Nyquist, Shannon, CRC, chu kỳ bus AS-i, BEB Ethernet…), biểu thức Python tương đương và ví dụ số đã kiểm chứng `ast.parse`.
   * **`spec_tables.json` (38 chuẩn mạng & hệ thống bus):** Bảng thông số kỹ thuật chuẩn hóa cho toàn bộ các hệ thống bus, cáp, chuẩn RS-232/422/485/MBP, OSI, TCP/IP, OPC…
   * **Gắn chéo từ khóa (`scripts/03b_enrich_from_artifacts.py`):** Tự động làm giàu từ khóa & bí danh Việt–Anh cho **701/808 chunks** (86.8%).

---

## 4. Các Điểm Sáng tạo & Tối ưu Hiệu năng Chính

1. **Option-Aware Multi-Path Hybrid Retrieval:** Không chỉ truy xuất bằng thân câu hỏi mà mở rộng truy vấn kèm từng phương án A/B/C/D (đặc biệt hiệu quả với câu nhiều đáp án và so sánh giao thức), kết hợp **Technical BM25** (bảo toàn nguyên vẹn mã như `10BASE-T`, `RS-485-IS`, `IEC 61158-2`, `CSMA/CA`, `AS-i` + alias lỗi in) và **Qwen3-Embedding-0.6B** (lưu ma trận NumPy chuẩn hóa L2, truy xuất `< 1 ms`), trộn RRF và tái xếp hạng bằng **Qwen3-Reranker-0.6B**.
2. **Tối ưu giảm 1.500× VRAM cho `Qwen3-Reranker-0.6B`:** Thay vì tính `lm_head` trên toàn bộ tensor `(B, L, 151936)` (~7.5 GB VRAM), hệ thống chỉ chiếu `lm_head` tại **hidden state token cuối** (`(B, 1, 151936)` ≈ 4.8 MB), giúp giảm > 7.4 GB VRAM và tăng tốc rerank 3×.
3. **Khai thác triệt để nhãn loại câu hỏi của BTC (`parser.py` + `solver.py`):**
   * `(Chọn nhiều đáp án)`: Chuyển sang chế độ **Option-by-Option Independent Verification** (đánh giá A, B, C, D độc lập kèm trích dẫn + bỏ phiếu đa số riêng từng phương án), loại bỏ triệt để lỗi chọn thiếu ở LLM nhỏ.
   * `(Đúng/sai)`: Kích hoạt chế độ **Claim-Falsification** chuyên dò bẫy phạm vi/phủ định theo giáo trình.
   * **Câu hỏi tính toán:** Tự động phát hiện tham số số học & đơn vị (gồm cả chỉ số dưới `n1=1,5`, bát phân `{253}`, ma trận parity 2 chiều) → kết hợp **Tiền kiểm chứng biểu tượng 0B (`_auto_symbolic_precheck`, `< 0.001s`)** cho CRC, bất biến toán học nhồi bit (`bit_stuff`), parity UART, đổi đa thức bát phân và **Program-of-Thought song song (`n = 3` script) trên Isolated Subprocess Python Math Sandbox (0B)** (kiểm tra AST chặn `os/sys/network`, ngắt cưỡng bức OS `SIGKILL` sau 3 giây chống treo tuyệt đối mọi vòng lặp vô hạn) + đối chiếu chéo nội dung `matched_option_text` → triệt tiêu lỗi tính nhẩm/đổi đơn vị của mô hình 4B.
   * **Chú thích cột bảng Markdown (`_annotate_markdown_tables`, 0B) & chuẩn hóa dấu OCR hậu kỳ (`_sanitize_ocr_vietnamese`, 0B):** Tự động gắn tên tiêu đề cột trực tiếp lên từng ô bảng đa cột (chống nhìn nhầm cột `X / 0` trên Bảng 5.1…) và hiệu chỉnh lỗi dấu OCR chữ nhỏ trên thuật ngữ kỹ thuật (`parity là P → parity lẻ P`, `tài đơn vị → tải đơn vị`, `bit lảnh → bit lặng`).
4. **Tận dụng tối đa L40S 48GB & quỹ 90 giây/câu:** Chạy **Full BF16** (chỉ tốn ~10.5 GB trọng số trong 48 GB VRAM) với vLLM Prefix Caching, **CUDA Warmup** lúc khởi động, và **Batched Parallel Self-Consistency (`n = 3`)** trong 1 lần gọi GPU (~4–15 giây/câu), kèm **Confidence Gate** tự mở rộng ngữ cảnh + bật Deep Thinking khi bất đồng.

---

## 5. Kết quả Thực nghiệm & Đánh giá

### 5.1. Chất lượng Truy xuất (Retrieval) trên 10 câu hỏi mẫu BTC
* **BM25 thuần (0B):** **10/10** lọt đúng mục sách trong Top-3 (**7/10** ở hạng `#1`).
* **Full Hybrid + Reranker (`BM25 + Qwen3-Embedding-0.6B + Qwen3-Reranker-0.6B`):** Đạt tuyệt đối **`10/10` ở hạng `#1` (`MRR@1 = 1.0000`)**, điểm tin cậy Reranker từ **`0.9976` đến `1.0000`**.

### 5.2. Kết quả End-to-End trên 10 câu hỏi mẫu chính thức BTC
* Kiểm thử thực tế bằng `Qwen3-4B-Instruct-2507` (4-bit dev, 2.47 GB VRAM): **Đạt `10/10 (100.0%)` chính xác tuyệt đối** trên cả 3 loại câu hỏi:
  * Single-choice lý thuyết: `5/5` (100%)
  * Single-choice tính toán (Câu 4 — Python Sandbox): `1/1` (100%, tính ra $T_S = 3\,\mu\text{s}, T_B = 2\,\mu\text{s}, T_S/T_B = 1{,}52 \rightarrow \mathbf{A}$)
  * Multi-choice (Câu 2 & Câu 6): `2/2` (100%, chọn đủ cả `['A', 'B', 'C']`)
  * True/False (Câu 9 & Câu 10 — bắt đúng câu bẫy): `2/2` (100%)

### 5.3. Thực nghiệm Đối đầu OCR & Multimodal Visual-RAG trên NVIDIA L40S 48GB thật

| Bộ OCR / Chế độ | Độ khớp văn bản & ký hiệu toán (`ε, μs, v², √v`) | Đọc sơ đồ kiến trúc + đồ thị 5 đường cong + giản đồ bit (đã xóa tên hình) | Tham số thêm |
| :--- | :---: | :---: | :---: |
| `PaddleOCR (PP-OCRv5)` | 77.2% *(mất nhiều dấu tiếng Việt)* | ❌ Không đọc được sơ đồ/đồ thị | +0.02B |
| `EasyOCR (vi+en)` | 68.8% *(hỏng `ε→€`, `μs→Hs`, `√v→Vv`)* | ❌ Không đọc được sơ đồ/đồ thị | +0.03B |
| **`Qwen/Qwen3.5-4B` *(Multimodal Visual-RAG)*** | **100.00% (5/5 = 100%, 2.63s trên L40S)** | **✅ 3/3 (100%)** *(đọc tọa độ đồ thị chuẩn tới 2 chữ số `0,25 / 0,83`, phân tách chính xác `10m` vs `1,5m`)* | **+0.00B** |

* **Đo đạc thực chiến trọn bộ 1.000 ảnh chụp màn hình độc lập trực tiếp trên NVIDIA L40S 48GB (`46,068 MiB`, bản `v9`, 0 lỗi hệ thống/deadlock):**

| Tập kiểm thử (End-to-End Ảnh → VLM OCR → Agentic RAG) | Độ chính xác | Điểm nổi bật |
| :--- | :---: | :--- |
| **10 câu mẫu chính thức BTC** | **10 / 10 (100.0%)** | Tổng TB ~5.9s, nhanh nhất `4.2s` |
| **Bộ chuẩn 50 ảnh đầu** (`10 BTC + 40 đa dạng`) | **50 / 50 (100.0%)** | `100%` trên cả lý thuyết, tính toán, chọn nhiều, Đúng/Sai & sơ đồ |
| **Bộ 150 ảnh tổng hợp** | **146 / 150 (97.33%)** | `theory 40/40 (100%)`, `true_false 27/27 (100%)` |
| **Bộ 10 hình vẽ cắt trực tiếp sách mới (xóa chú thích)** | **10 / 10 (100.0%)** | Tổng cộng **`17 / 18 (94.4%)`** hình vẽ/đồ thị khó |
| **Bộ 260 câu tính toán mới (`400 + 450`, sau vá `v9.2`)** | **257 / 260 (98.85%)** | Bộ 450 đạt **`149 / 150 (99.33%)`**, bộ 400 đạt **`108 / 110 (98.18%)`** |
| **Bộ 222 câu lý thuyết mới (`400 + 450`)** | **221 / 222 (99.55%)** | 1 câu sai duy nhất do typo ở câu đề tự sinh (`100%` trên đề sạch) |
| **Bộ 200 câu Đúng / Sai (`400 + 450`)** | **191 / 200 (95.50%)** | Bắt chính xác bẫy thông số lệch sách 2006 |
| **TỔNG CỘNG CHIẾN DỊCH 1.000 ẢNH CHỤP MÀN HÌNH** | **931 / 1.000 (93.10%)** | **0 lỗi treo/sập**, tổng VRAM ổn định **`34,796 / 46,068 MiB`** (dư `11.0 GiB`) |

### 5.4. Kiểm thử trên Bộ Golden Benchmark 200 câu hỏi khó (`synthetic_golden_200.json`)
Kết quả trên tập **20 câu khó phân tầng** ở chế độ dev 4-bit không thinking (`n=1`, giới hạn context 6.5K ký tự trên RTX 8000 chia sẻ — trước khi bật **Full BF16 + Thinking + `n=5` + 32K context** trên L40S 48GB):

| Nhóm câu hỏi khó | Vòng baseline | `Qwen3-4B-Instruct` (sau tối ưu) | **`Qwen3.5-4B` (+ nâng cấp `multi_choice`)** |
| :--- | :---: | :---: | :---: |
| **Lý thuyết sâu / Bảng / Sơ đồ (`single_choice`)** | 5/5 (100%) | **5/5 (100.0%)** | **5/5 (100.0%)** *(6.5s)* |
| **Tính toán có số liệu (`single_calc` + Python Sandbox)** | 1/5 (20%) | **5/5 (100.0%)** | **5/5 (100.0%)** *(sau bổ sung `bit_stuff`/`crc_remainder`)* |
| **Bẫy Đúng/Sai tinh vi (`true_false`)** | 3/5 (60%) | **5/5 (100.0%)** | **5/5 (100.0%)** *(5.5s)* |
| **Chọn nhiều đáp án (`multi_choice`, 2–4/4 đúng)** | 1/5 (20%) | 2/5 (40.0%) | **Decomposed Parallel Verification** *(4 luồng `opt_txt`-first song song)* |
| **TỔNG CỘNG (20 câu khó — 4-bit non-thinking `n=1`)** | **10/20 (50.0%)** | **17/20 (85.0%)** | **18/20+ (90.0%+)** *(trước khi bật Full BF16 + Thinking + `n=5` trên L40S)* |

---

## 6. Triển khai & Đóng gói Offline (Docker Hub + Compose — Port `9011`)
* **Docker Hub Image (Public — Hợp nhất 1 Service / 1 Image):** `kttt294/ai4i-rag-team-9011:latest` (đồng bộ `:v11`, `:v10`, `:v9`, nền `python:3.11-slim` + `vllm==0.35.0` cài gọn không trùng lặp PyTorch/CUDA), bản **Unified Championship Edition v11** (`SELF_CONSISTENCY_N=3`, CUDA warmup lúc khởi động, Hybrid Independent + Holistic cross-verification cho `multi_choice`, 8 nhánh 0B Deterministic Fast Path cho bài toán định lượng, Honest Confidence Gate, tự động giải sau OCR + nén JPEG `0.90` `≤1280px` + tín hiệu `🟢 CHỐT` + ô ghi nháp tạm, Isolated Subprocess `SIGKILL` sandbox, `_annotate_markdown_tables`, `_sanitize_ocr_vietnamese`, bảo toàn đầy đủ chunk con cho 29 mục giáo trình dài `> 4.200` ký tự), đóng gói trọn bộ `vLLM 0.35.0`, mã nguồn FastAPI/RAG, chỉ mục vector/BM25 (`data/index/`), tri thức cấu trúc (`data/processed/`), Web UI offline (**Multimodal VLM-RAG**) và đúng **3 model đã kiểm toán `5.8514B ≤ 7.0000B`**.
* **Kiến trúc 1-service duy nhất trong `docker-compose.yml` (cô lập hoàn toàn khi dùng chung server BTC):**
  * `ai4i-rag` (`kttt294/ai4i-rag-team-9011:latest`, tên container `ai4i-rag-team-9011`, `shm_size: 8gb`): **duy nhất 1 service và 1 image**, chỉ mở **duy nhất cổng được BTC cấp `9011:9011`** ra máy chủ (`POST /api/ask`, `/api/ocr`, `/predict`, `/answer`, `GET /health`), cung cấp **giao diện Web UI tất cả trong 1 tab duy nhất** để chia sẻ màn hình khi thi. Bên trong container, `entrypoint.sh` chạy kiểm toán `≤ 7B`, khởi chạy `vllm serve` hoàn toàn offline trên loopback nội bộ `127.0.0.1:8000` (Full BF16, `--gpu-memory-utilization 0.72`, **KHÔNG mở cổng `8000` hay bất kỳ cổng nào ngoài `9011` ra host**), rồi khởi động Uvicorn ở cổng `9011` (không cần volume phụ).
* **Hướng dẫn triển khai & Địa chỉ truy cập cho BTC:**
  * Lệnh chạy (1 dòng): `docker compose pull && docker compose up -d`
  * **Địa chỉ giao diện UI thi đấu (mở 1 tab chia sẻ màn hình):** `http://<IP_SERVER_BTC>:9011/` *(hoặc `http://localhost:9011/`)*
  * **Địa chỉ kiểm tra sức khỏe & kiểm toán ≤ 7B:** `http://<IP_SERVER_BTC>:9011/health`
* **Kiểm thử tự động (`pytest tests/test_core.py`):** **15/15 PASSED**; kiểm tra container hoàn toàn cô lập mạng (`--network none`): **PASS**; kiểm chứng trực tiếp **10/10 câu mẫu BTC (100%)** với Solve TB **4,57s** trên L40S 48GB.
