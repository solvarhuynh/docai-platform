"""CLI kiểm tra prompt cho pipeline Track B scaffold."""

import argparse
from pathlib import Path

from docai.shared.schema import DocumentType
from docai.track_b import VLMDocumentParser


def main() -> int:
    parser = argparse.ArgumentParser(description="Track B: contract VLM pipeline")
    parser.add_argument("--image", required=True, type=Path)
    args = parser.parse_args()
    if not args.image.is_file():
        parser.error(f"Không tìm thấy file: {args.image}")

    vlm = VLMDocumentParser()
    print(f"Track B scaffold | input={args.image} | model=NOT SELECTED")
    print(vlm.build_prompt(DocumentType.CONTRACT))
    print("Inference chưa được triển khai.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
