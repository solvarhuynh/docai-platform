"""Parser VLM dùng chung cho scaffold Track B, giới hạn ở hợp đồng."""

import json
from pathlib import Path
from typing import Any

from docai.shared.schema import DocumentType, UnifiedDocumentOutput


class VLMDocumentParser:
    """Tạo prompt hợp đồng và kiểm tra response; model chưa được kết nối."""

    def __init__(self, model_name: str | None = None) -> None:
        self.model_name = model_name
        self.endpoint_url = None

    def build_prompt(self, document_type: DocumentType) -> str:
        if document_type != DocumentType.CONTRACT:
            raise ValueError("DocAI hiện chỉ xử lý hợp đồng.")
        request = "parties, effective dates, key clauses, verbatim clause text, and source page"
        return (
            "Extract only information supported by the contract. Do not infer missing values "
            "or provide legal advice. "
            f"Return JSON for document_type={document_type.value} with fields for: {request}. "
            "Each field must include field_name, field_value, page_number, raw_text, "
            "and bounding_box when available."
        )

    def parse(self, image_input: str | Path | Any, document_type: DocumentType) -> UnifiedDocumentOutput:
        raise NotImplementedError("Track B model inference chưa được triển khai.")

    @staticmethod
    def parse_raw_json_to_output(
        raw_json: str, document_type: DocumentType, latency_ms: float | None = None
    ) -> UnifiedDocumentOutput:
        if document_type != DocumentType.CONTRACT:
            raise ValueError("DocAI hiện chỉ xử lý hợp đồng.")
        payload = json.loads(raw_json)
        payload.setdefault("document_type", document_type.value)
        payload.setdefault("pipeline_track", "track_b_vlm")
        if latency_ms is not None:
            payload.setdefault("execution_time_ms", latency_ms)
        return UnifiedDocumentOutput.model_validate(payload)
