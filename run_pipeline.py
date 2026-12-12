"""Unified CLI runner for the ARI-7 45-second 9:16 animation pipeline."""

import argparse
import importlib


def run_step(module_name: str) -> None:
    mod = importlib.import_module(module_name)
    mod.main()


def main() -> None:
    parser = argparse.ArgumentParser(description="ARI-7 Viral Animation Pipeline")
    parser.add_argument(
        "--step",
        type=int,
        choices=[1, 2, 3, 4],
        help="Run a specific step (1=Images, 2=Veo Videos, 3=ElevenLabs Audio, 4=Assemble MP4)",
    )
    parser.add_argument("--all", action="store_true", help="Run all 4 steps sequentially")
    args = parser.parse_args()

    steps = {
        1: "1_generate_assets",
        2: "2_generate_video",
        3: "3_generate_audio",
        4: "4_assemble_video",
    }

    if args.all:
        for s in [1, 2, 3, 4]:
            run_step(steps[s])
    elif args.step:
        run_step(steps[args.step])
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
