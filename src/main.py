import argparse
import os
from generator import generate_smart_home_data

def main():
    parser = argparse.ArgumentParser(description="Smart Home Synthetic Data Generator")
    parser.add_argument("--rows", type=int, default=1000, help="Number of rows to generate")
    parser.add_argument("--cadence", type=int, default=5, help="Seconds between events")
    parser.add_argument("--out_dir", type=str, default="../data", help="Output directory")
    args = parser.parse_args()

    # ✅ Always resolve absolute path
    out_dir = os.path.abspath(args.out_dir)

    # ✅ Always ensure the directory exists
    os.makedirs(out_dir, exist_ok=True)

    print(f"Generating {args.rows} events (cadence {args.cadence}s) ...")

    file_path = generate_smart_home_data(
        args.rows,
        cadence_seconds=args.cadence,
        out_dir=out_dir
    )

    print(f"✅ Data generated and saved at: {file_path}")


if __name__ == "__main__":
    main()