"""Recommended entrypoint for the four-finger synchronized motion."""

from servo_programs import run_four_finger_sync_cycle


def main() -> None:
    run_four_finger_sync_cycle()


if __name__ == "__main__":
    main()
