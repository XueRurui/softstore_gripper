"""Recommended entrypoint for the S1 home/debug position."""

from servo_programs import run_gripper_spacing_home


def main() -> None:
    run_gripper_spacing_home()


if __name__ == "__main__":
    main()
