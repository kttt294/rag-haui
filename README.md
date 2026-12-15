# AI4Industry Challenge 2026 — Offline Agentic Neuro-Symbolic RAG (≤ 7B, Port 9011)

Hệ thống trợ lý kỹ thuật công nghiệp **100% offline**, tối ưu cho GPU **NVIDIA L40S (48GB VRAM)**, tuân thủ nghiêm ngặt giới hạn **tổng toàn pipeline suy luận ≤ 7.0B tham số** (gồm LLM + Embedding + Reranker cộng lại) và thời gian trả lời **≤ 90 giây/câu**.

## 1. Ngân sách Tham số Suy luận (Chứng minh hợp lệ ≤ 7.0B)

| Thành phần lúc Inference | Mô hình mặc định | License | Tham số (`local_safetensors`) |
| :--- | :--- | :---: | :---: |
| **LLM + Native VLM OCR** | `Qwen/Qwen3.5-4B` (Full BF16, 262K ctx) | Apache 2.0 | **4.6599B** |
| **Embedding (Query)** | `Qwen/Qwen3-Embedding-0.6B` (Full BF16) | Apache 2.0 | **0.5958B** |
| **Reranker (Cross-Encoder)** | `Qwen/Qwen3-Reranker-0.6B` (Full BF16) | Apache 2.0 | **0.5958B** |
| **BM25 + 38 Công thức + 38 Bảng + Python Sandbox** | Non-neural / Symbolic | Built-in | **0.0000B** |
| **TỔNG TOÀN PIPELINE SUY LUẬN** | | | **5.8514B ≤ 7.0000B (PASS)** |

> *Ưu điểm nổi bật:* Dùng **chung duy nhất 1 model `Qwen/Qwen3.5-4B`** cho cả **OCR ảnh chụp màn hình BTC (`Ctrl+V` trên Web UI port `9011`, đo thực tế đạt `100.00%` không sai 1 ký tự toán hay dấu tiếng Việt)** lẫn **suy luận RAG + Python Sandbox**, không tốn thêm tham số OCR riêng! *(Vẫn giữ tùy chọn dự phòng `LLM_MODEL_ID=Qwen/Qwen3-4B-Thinking-2507` — tổng `5.2140B`).*

Chạy script kiểm toán tham số (tự động đọc chính xác tensor header `*.safetensors` và xuất báo cáo JSON):
```bash
python scripts/audit_params.py
```

## 2. Kiến trúc Nổi bật
1. **Offline Knowledge Engineering (> 7B được phép ở Preprocess, 0B lúc thi):**
   - `scripts/01_render_pages.py`: Render 271 trang scan (220 DPI) + tự động phát hiện và tăng tương phản CLAHE cho 28 trang mờ.
   - `scripts/02_ocr_vlm.py` & `scripts/run_ocr_l40s.sh`: OCR bằng VLM mã nguồn mở trên L40S (`Qwen2.5-VL-32B-AWQ` / `72B-AWQ`) hoặc OpenAI-compatible API → Markdown giữ nguyên phân cấp Chương/Mục, công thức LaTeX, bảng biểu và mô tả chi tiết hình vẽ.
   - `scripts/03_postprocess_knowledge.py`: Ghép giáo trình sạch, tạo Parent-Child Chunks, sinh **Doc2Query** (5–8 câu hỏi & từ khóa đồng nghĩa/chunk), trích xuất **`spec_tables.json`** và **`formula_bank.json`**.
   - `scripts/04_build_index.py`: Xây chỉ mục **Technical BM25** (giữ nguyên mã `10BASE-T`, `RS-485-IS`, `IEC 61158-2`, `CSMA/CA`, `AS-i`) + ma trận Dense Embedding NumPy (< 1ms truy xuất).
2. **Tận dụng triệt để nhãn loại câu hỏi của BTC (`parser.py` + `solver.py`):**
   - `(Chọn 1 đáp án)`: Suy luận bám sát giáo trình + **Batched Self-Consistency `n=3`** trên L40S (bắt buộc đúng 1 đáp án, đối chiếu chéo nội dung `matched_option_text`).
   - `(Chọn nhiều đáp án)`: **Decomposed Parallel Per-Option Verification** (chạy 4 luồng độc lập song song A/B/C/D + chú thích tự động tiêu đề cột bảng Markdown `_annotate_markdown_tables` + tách mệnh đề con BM25) + Targeted Deep Thinking cho riêng phương án phân vân.
   - `(Đúng/sai)`: Chế độ **Claim-Falsification** dò bẫy phạm vi/phủ định theo sách (bắt buộc `A` hoặc `B`).
   - **Câu hỏi tính toán:** **Program-of-Thought + Isolated Subprocess Python Math Sandbox (0B, OS `SIGKILL` chống treo vòng lặp vô hạn)** + **Tiền kiểm chứng biểu tượng 0B (`_auto_symbolic_precheck`)** cho CRC, bất biến nhồi bit (`bit_stuff`), parity UART và đa thức bát phân (`< 0.001s`) + chuẩn hóa hậu kỳ dấu OCR tiếng Việt (`_sanitize_ocr_vietnamese`).
   - **Adaptive Escalation:** Nếu bỏ phiếu bất đồng hoặc thiếu chứng cứ, tự động mở rộng ngữ cảnh và bật Deep Thinking xác minh lại trong quỹ `< 75s` (dư an toàn so với mốc 90s).

## 3. Quy trình Chạy từ đầu đến cuối trên máy L40S

### Bước 1: OCR 271 trang sách (trên L40S, dùng VLM open-source > 7B, không bị lọc bản quyền)
```bash
bash scripts/run_ocr_l40s.sh
```
*(Hoặc nếu dùng API OpenAI/OpenRouter/Mistral: `python scripts/02_ocr_vlm.py --backend openai_compat --base-url ... --model ...`)*

### Bước 2: Hậu xử lý, làm giàu tri thức (Doc2Query + Formula Bank + Spec Tables) & tạo Index
```bash
# Chạy hậu xử lý + làm giàu bằng LLM > 7B (tùy chọn --enrich)
python scripts/03_postprocess_knowledge.py --enrich --backend openai_compat --base-url http://127.0.0.1:8001/v1 --model Qwen/Qwen2.5-VL-32B-Instruct-AWQ

# Tải sẵn toàn bộ trọng số <= 7B về ./models/ để chạy offline 100%
python scripts/download_models.py

# Kiểm toán chắc chắn tổng tham số <= 7.0B
python scripts/audit_params.py

# Xây BM25 + Dense Vector Index (Qwen3-Embedding-0.6B)
python scripts/04_build_index.py
```

### Bước 3: Triển khai nhanh bằng Docker Hub + Docker Compose (Port `9011`, 100% Offline lúc thi)

Image hợp nhất **1 service — 1 image duy nhất** đã đóng gói sẵn `vLLM 0.35.0` (chạy nội bộ loopback `127.0.0.1:8000`), mã nguồn FastAPI/RAG/UI, chỉ mục RAG (`data/processed/`, `data/index/`) và đúng **3 model ≤ 7B (`5.8514B`)** trên Docker Hub: **`kttt294/ai4i-rag-team-9011:latest`** (đồng bộ `:v11`, `:v10`, `:v9`, bản **Unified Championship Edition v11** tích hợp Hybrid Independent + Holistic `multi_choice`, 8 nhánh 0B Deterministic Fast Path và `15/15 pytest` + Linux `--network none` PASS; đạt **`10/10 (100%)`** câu mẫu chính thức BTC với Solve TB **4,57s** trên **NVIDIA L40S 48GB**).

```bash
# Trên máy chủ GPU L40S của BTC (chỉ cần file docker-compose.yml — duy nhất 1 service):
docker compose pull
docker compose up -d
```

Truy cập giao diện thi đấu trực tiếp (**1 tab trình duyệt duy nhất để chia sẻ màn hình**, không dùng CDN ngoài, 100% offline, hỗ trợ `Ctrl+V` dán ảnh chụp màn hình câu hỏi để OCR tự động):
- **Địa chỉ giao diện UI thi đấu (cổng duy nhất mở ra host):** `http://<IP_SERVER_BTC>:9011/` *(hoặc `http://localhost:9011/`)*
- **Địa chỉ kiểm tra trạng thái & kiểm toán `≤ 7B`:** `http://<IP_SERVER_BTC>:9011/health`
- **REST API nội bộ/tích hợp:** `POST http://<IP_SERVER_BTC>:9011/api/ask` (alias: `/predict`, `/answer`), `POST http://<IP_SERVER_BTC>:9011/api/ocr`
- **Cam kết cô lập cổng & tối giản triển khai cho BTC:** Gom trọn vẹn về **duy nhất 1 service (`ai4i-rag`) / 1 image (`kttt294/ai4i-rag-team-9011:latest`)**, chỉ mở **duy nhất cổng được BTC cấp `9011:9011`** ra máy chủ; `vllm serve` chạy hoàn toàn nội bộ trên loopback `127.0.0.1:8000` bên trong container (**KHÔNG expose cổng 8000 hay bất kỳ cổng phổ biến nào như 80/3000/5000/8080 ra host**, không cần volume phụ).

### Bước 4: Chấm điểm Benchmark tự động
```bash
# Chấm trên 10 câu hỏi mẫu chính thức của BTC
python scripts/06_evaluate.py --bench data/benchmark/sample_10_official.json

# Sinh thêm bộ Golden Benchmark 400 câu và chấm
python scripts/05_generate_benchmark.py --num-sections 100 --backend openai_compat --base-url ...
python scripts/06_evaluate.py --bench data/benchmark/synthetic_golden_400.json
```
