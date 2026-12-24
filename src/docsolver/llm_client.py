"""Async OpenAI-compatible client talking exclusively to local offline vLLM (<= 7B pipeline)."""

from __future__ import annotations

import re
import time
from dataclasses import dataclass

from .config import Settings

_THINK_RE = re.compile(r"<think>(.*?)</think>", flags=re.DOTALL | re.IGNORECASE)


@dataclass
class LLMGeneration:
    content: str
    thinking: str
    raw_content: str


def split_thinking(raw: str) -> LLMGeneration:
    raw = (raw or "").strip()
    m = _THINK_RE.search(raw)
    if m:
        thinking = m.group(1).strip()
        content = _THINK_RE.sub("", raw).strip()
        return LLMGeneration(content=content, thinking=thinking, raw_content=raw)
    # Handle Qwen3/3.5 chat templates where <think> was prefilled in the prompt (only </think> appears in output)
    if "</think>" in raw.lower():
        parts = re.split(r"</think>", raw, maxsplit=1, flags=re.IGNORECASE)
        return LLMGeneration(content=parts[1].strip(), thinking=parts[0].strip(), raw_content=raw)
    # Handle truncated unclosed <think> gracefully
    if "<think>" in raw.lower():
        parts = re.split(r"<think>", raw, maxsplit=1, flags=re.IGNORECASE)
        return LLMGeneration(content=parts[0].strip(), thinking=parts[1].strip(), raw_content=raw)
    return LLMGeneration(content=raw, thinking="", raw_content=raw)


def normalize_image_data_url(image_base64: str, mime_type: str = "image/png") -> str:
    """Normalize raw base64 or data URL into a valid data:<mime>;base64,... URL."""
    b64_clean = image_base64.strip()
    if b64_clean.startswith("data:") and "," in b64_clean:
        header, b64_clean = b64_clean.split(",", 1)
        m_mime = re.search(r"data:([^;]+)", header)
        if m_mime:
            mime_type = m_mime.group(1)
    return f"data:{mime_type};base64,{b64_clean}"


class LocalVLLMClient:
    """Calls local offline vLLM server on 127.0.0.1:8000 with batched n-way Self-Consistency."""

    def __init__(self, cfg: Settings) -> None:
        import httpx

        self.cfg = cfg
        self.base_url = cfg.vllm_base_url.rstrip("/")
        self.model = cfg.llm_model_id
        self._client = httpx.AsyncClient(
            base_url=self.base_url,
            headers={"Authorization": f"Bearer {cfg.vllm_api_key}"},
            timeout=httpx.Timeout(connect=5.0, read=70.0, write=15.0, pool=5.0),
        )

    async def health_check(self) -> tuple[bool, str]:
        try:
            r = await self._client.get("/models", timeout=3.0)
            if r.status_code == 200:
                data = r.json()
                ids = [m.get("id", "") for m in data.get("data", [])]
                if ids:
                    self.model = ids[0]
                return True, f"vLLM online ({self.model})"
            return False, f"vLLM status {r.status_code}"
        except Exception as exc:
            return False, f"vLLM unreachable: {exc}"

    async def generate_batch(
        self,
        system_prompt: str,
        user_prompt: str,
        n: int = 1,
        temperature: float | None = None,
        max_tokens: int | None = None,
        timeout_sec: float = 55.0,
        enable_thinking: bool = False,
        image_url: str | None = None,
    ) -> list[LLMGeneration]:
        """Generate n parallel completions in a single batched GPU call on L40S (text or multimodal)."""
        temp = self.cfg.llm_temperature if temperature is None else temperature
        if n == 1 and temperature is None:
            temp = 0.2
        default_max = self.cfg.llm_max_tokens if enable_thinking else 768
        user_content: str | list[dict] = (
            [
                {"type": "image_url", "image_url": {"url": image_url}},
                {"type": "text", "text": user_prompt},
            ]
            if image_url
            else user_prompt
        )
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content},
            ],
            "n": max(1, n),
            "temperature": temp,
            "top_p": self.cfg.llm_top_p,
            "max_tokens": max_tokens or default_max,
            "chat_template_kwargs": {"enable_thinking": enable_thinking},
        }
        r = await self._client.post("/chat/completions", json=payload, timeout=timeout_sec)
        r.raise_for_status()
        data = r.json()
        out: list[LLMGeneration] = []
        for choice in data.get("choices", []):
            msg = choice.get("message", {})
            raw_text = msg.get("content") or ""
            reasoning_content = msg.get("reasoning_content") or ""
            gen = split_thinking(raw_text)
            if reasoning_content and not gen.thinking:
                gen = LLMGeneration(content=gen.content, thinking=reasoning_content, raw_content=raw_text)
            out.append(gen)
        return out

    async def ocr_question_image(
        self,
        image_base64: str,
        mime_type: str = "image/png",
        timeout_sec: float = 25.0,
    ) -> tuple[str, float]:
        """Native VLM OCR (0 extra params via Qwen3.5-4B, non-thinking fast mode ~2-4s on L40S)."""
        t0 = time.perf_counter()
        data_url = normalize_image_data_url(image_base64, mime_type)

        ocr_prompt = (
            "Chép NGUYÊN VĂN chính xác 100% câu hỏi trắc nghiệm và các phương án A, B, C, D trong ảnh màn hình thi đấu:\n"
            "1. BỎ QUA HOÀN TOÀN các thành phần giao diện thừa: vòng tròn đồng hồ đếm ngược thời gian ở góc trên phải (ví dụ số 90, 85, 85s, 01:25), dòng tiêu đề như 'CÂU HỎI #...', bảng điểm, nút bấm (Copy, Bấm chuông...), thanh trình duyệt.\n"
            "2. NHÃN LOẠI CÂU HỎI ở góc trên trái (như 'CHỌN 1 ĐÁP ÁN', 'CHỌN NHIỀU ĐÁP ÁN', 'CÓ NHIỀU ĐÁP ÁN ĐÚNG', 'ĐÚNG/SAI', 'ĐÚNG HAY SAI'): giữ lại ở đầu câu trong ngoặc đơn, ví dụ (Chọn 1 đáp án), (Chọn nhiều đáp án), (Đúng/sai).\n"
            "3. CÁC PHƯƠNG ÁN DẠNG THẺ LƯỚI 2×2 (A bên trái, B bên phải; C bên trái, D bên phải): chép đầy đủ, tách mỗi phương án trên một dòng riêng theo đúng định dạng 'A. ...', 'B. ...', 'C. ...', 'D. ...' đúng thứ tự A → B → C → D (kể cả khi trên ảnh chữ A/B/C/D nằm trong ô vuông không có dấu chấm). Nếu là câu Đúng/Sai không có thẻ A/B thì chỉ chép nguyên văn mệnh đề câu hỏi.\n"
            "4. Giữ nguyên tuyệt đối dấu tiếng Việt, ký hiệu toán học (→, v², √v, ε, μs, ·, /, %, Ω, ≈), dấu phẩy thập phân. "
            "ĐẶC BIỆT CẨN THẬN dấu thanh tiếng Việt dễ nhầm trong thuật ngữ kỹ thuật: phân biệt tuyệt đối 'parity lẻ' với 'parity chẵn' (TUYỆT ĐỐI KHÔNG đọc nhầm 'parity lẻ' thành 'parity là'), 'tải đơn vị' (không thành 'tài đơn vị'), 'bit lặng' (không thành 'bit lảnh'). "
            "ĐẶC BIỆT CẨN THẬN với các chuỗi bit nhị phân dài (ví dụ 101111100111110) hoặc số bát phân/hex: ĐẾM CHÍNH XÁC từng chữ số '0' và '1' liên tiếp, tuyệt đối không bỏ sót hay thêm dù chỉ 1 bit!\n"
            "5. HÌNH MINH HỌA TRONG ĐỀ: Chỉ khi bên trong nội dung câu hỏi THỰC SỰ CÓ HÌNH VẼ / SƠ ĐỒ / ĐỒ THỊ / GIẢN ĐỒ / BẢNG BIỂU kỹ thuật minh họa thì mới mô tả THẬT CHI TIẾT trong thẻ [HÌNH: ...] ngay dưới câu hỏi:\n"
            "- Nếu là ĐỒ THỊ / BIỂU ĐỒ: ghi rõ tên trục tung, trục hoành, các mốc chia, tên từng đường cong, và đọc chính xác GIÁ TRỊ TRỤC TUNG (y) của từng đường cong tại các mốc quan trọng.\n"
            "- Nếu là SƠ ĐỒ MẠNG / KIẾN TRÚC / GIẢN ĐỒ BIT: liệt kê rõ từng khối, từng mũi tên và GẮN ĐÚNG nhãn/thông số khoảng cách/bit với đúng mũi tên đó.\n"
            "QUAN TRỌNG: TUYỆT ĐỐI KHÔNG coi vòng tròn đồng hồ đếm ngược, khung thẻ A/B/C/D hay nút giao diện là [HÌNH: ...]. Nếu câu hỏi CHỈ có chữ (kể cả khi đề có nhắc tên 'Hình 4.1' hay 'sơ đồ' nhưng không vẽ hình trong ảnh), TUYỆT ĐỐI KHÔNG viết thẻ [HÌNH: ...].\n"
            "CHỈ xuất nguyên văn câu hỏi, thẻ [HÌNH: ...] (chỉ khi thực sự có hình kỹ thuật) và các phương án; KHÔNG giải hay chọn đáp án."
        )
        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {"type": "image_url", "image_url": {"url": data_url}},
                        {"type": "text", "text": ocr_prompt},
                    ],
                }
            ],
            "temperature": 0.0,
            "max_tokens": 1024,
            "chat_template_kwargs": {"enable_thinking": False},
        }
        r = await self._client.post("/chat/completions", json=payload, timeout=timeout_sec)
        r.raise_for_status()
        data = r.json()
        raw = data["choices"][0]["message"].get("content") or ""
        text = split_thinking(raw).content.strip()
        return text, round(time.perf_counter() - t0, 2)

    async def close(self) -> None:
        await self._client.aclose()
