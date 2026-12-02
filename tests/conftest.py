"""Pytest configuration và fixtures dùng chung cho test suite."""

import pytest

from docai.shared.schema import (
    BoundingBox,
    DocumentType,
    ExtractedField,
    UnifiedDocumentOutput,
)


@pytest.fixture
def sample_contract_output() -> UnifiedDocumentOutput:
    """Tạo fixture clause output cho hợp đồng nhiều trang."""
    return UnifiedDocumentOutput(
        document_type=DocumentType.CONTRACT,
        fields=[
            ExtractedField(
                field_name="termination_clause",
                field_value="Either party may terminate this Agreement with written notice.",
                confidence=0.98,
                bounding_box=BoundingBox(xmin=10.0, ymin=20.0, xmax=200.0, ymax=50.0),
                page_number=12,
                raw_text="Either party may terminate this Agreement with written notice.",
            ),
        ],
        overall_confidence=0.96,
        pipeline_track="track_a_classic",
    )
