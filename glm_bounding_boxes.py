from pathlib import Path
import argparse

from glmocr import parse


ROOT = Path(__file__).resolve().parent
CONFIG_PATH = ROOT / "config.yaml"
OUTPUT_DIR = ROOT / "results"


def main() -> None:
    parser = argparse.ArgumentParser(description="Run GLM OCR and save bounding box results.")
    parser.add_argument("input_path", type=Path, help="Path to the input image file.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=OUTPUT_DIR,
        help="Directory where results will be written.",
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=CONFIG_PATH,
        help="Path to the OCR config file.",
    )
    args = parser.parse_args()

    result = parse(
        str(args.input_path.resolve()),
        config_path=str(args.config.resolve()),
        mode="selfhosted",
    )

    result.save(output_dir=str(args.output_dir.resolve()))
    print(f"OK. Resultado guardado en: {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()