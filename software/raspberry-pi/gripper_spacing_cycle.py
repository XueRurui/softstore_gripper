"""Recommended entrypoint for the S1 gripper spacing sequence."""

from servo_programs import run_gripper_spacing_cycle


def main() -> None:
    run_gripper_spacing_cycle()


if __name__ == "__main__":
    main()
