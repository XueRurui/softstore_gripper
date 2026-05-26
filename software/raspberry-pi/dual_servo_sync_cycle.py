"""Recommended entrypoint for the S2/S3 synchronized motion."""

from servo_programs import run_dual_servo_sync_cycle


def main() -> None:
    run_dual_servo_sync_cycle()


if __name__ == "__main__":
    main()
