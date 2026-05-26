"""Recommended entrypoint for the S6 single-servo test sequence."""

from servo_programs import run_single_servo_s6_cycle


def main() -> None:
    run_single_servo_s6_cycle()


if __name__ == "__main__":
    main()
