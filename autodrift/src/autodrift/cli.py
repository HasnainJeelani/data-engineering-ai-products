import argparse
from autodrift.core.runner import run_autodrift


def main():
    parser = argparse.ArgumentParser(description="AutoDrift - Data Drift Detection")
    parser.add_argument("--ref", required=True, help="Reference dataset path")
    parser.add_argument("--cur", required=True, help="Current dataset path")
    parser.add_argument("--config", required=True, help="Config YAML path")

    args = parser.parse_args()

    results = run_autodrift(args.ref, args.cur, args.config)

    for result in results:
        print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    main()