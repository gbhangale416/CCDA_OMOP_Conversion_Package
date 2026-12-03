
import argparse
import subprocess
import sys
from pathlib import Path

def convert_ccda(input_file):
    root = Path(__file__).resolve().parent

    input_file = Path(input_file).resolve()

    if not input_file.exists():
        raise FileNotFoundError(f"CCDA file not found: {input_file}")

    # Prepare a temporary input directory
    input_dir = root / "input"
    output_dir = root / "output"
    logs_dir = root / "logs"

    input_dir.mkdir(exist_ok=True)
    output_dir.mkdir(exist_ok=True)
    logs_dir.mkdir(exist_ok=True)

    # Copy the supplied CCDA into the repository resources
    import shutil
    shutil.copy2(input_file, input_dir / input_file.name)

    # Check vocabulary map
    map_file = root / "resources" / "map.csv"
    if not map_file.exists():
        raise FileNotFoundError(
            "resources/map.csv is missing. "
            "Create it using map_stub.csv for testing."
        )

    # Run the repository conversion engine
    command = [
        sys.executable,
        "-m",
        "ccda_to_omop.data_driven_parse",
        "-d",
        str(input_dir),
        "-c"
    ]

    subprocess.run(
        command,
        cwd=root / "src",
        check=True
    )

    print("CCDA conversion completed.")
    print(f"Check OMOP CSV output in: {output_dir}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Convert CCDA XML to OMOP CSV"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to CCDA XML file"
    )

    args = parser.parse_args()
    convert_ccda(args.input)
