"""Reusable motion programs for the Raspberry Pi servo scripts."""

from __future__ import annotations

from collections.abc import Iterable, Sequence

from servo_runtime import ServoController

S1_PIN = 12
S2_PIN = 13
S3_PIN = 14
S4_PIN = 15
S5_PIN = 16
S6_PIN = 17
S7_PIN = 18

DUAL_SERVO_PINS = (S2_PIN, S3_PIN)
FOUR_FINGER_PINS = (S4_PIN, S5_PIN, S6_PIN, S7_PIN)

MotionStep = tuple[float, float]


def _remaining_hold(hold_seconds: float, settle_seconds: float, reset_before_move: bool) -> float:
    overhead = settle_seconds * (2 if reset_before_move else 1)
    return max(0.0, hold_seconds - overhead)


def run_single_servo_sequence(
    pin: int,
    steps: Sequence[MotionStep],
    *,
    settle_seconds: float = 0.0,
    reset_before_move: bool = False,
    label: str | None = None,
) -> None:
    """Run a timed angle sequence on a single servo."""
    with ServoController([pin]) as controller:
        for angle, hold_seconds in steps:
            if label is not None:
                print(f"{label}: move to {angle} deg")
            controller.move(
                pin,
                angle,
                settle_seconds=settle_seconds,
                reset_before_move=reset_before_move,
            )
            controller.hold(_remaining_hold(hold_seconds, settle_seconds, reset_before_move))


def run_synchronized_sequence(
    pins: Iterable[int],
    steps: Sequence[MotionStep],
    *,
    settle_seconds: float = 0.0,
    reset_before_move: bool = False,
    label: str | None = None,
) -> None:
    """Run the same timed angle sequence on several servos."""
    pins = tuple(pins)
    with ServoController(pins) as controller:
        for angle, hold_seconds in steps:
            if label is not None:
                print(f"{label}: move to {angle} deg")
            controller.move_all(
                angle,
                settle_seconds=settle_seconds,
                reset_before_move=reset_before_move,
            )
            controller.hold(_remaining_hold(hold_seconds, settle_seconds, reset_before_move))


def run_fixed_angle_demo(
    pins: Iterable[int],
    angle: float,
    *,
    hold_seconds: float = 1.0,
    label: str,
) -> None:
    """Move one or more servos to a fixed angle and hold briefly."""
    pins = tuple(pins)
    pin_text = ", ".join(f"GPIO{pin}" for pin in pins)
    print(f"{label}: move {pin_text} to {angle} deg")

    with ServoController(pins) as controller:
        controller.move_all(angle)
        controller.hold(hold_seconds)

    print("GPIO cleanup complete.")


def run_gripper_spacing_cycle() -> None:
    run_single_servo_sequence(
        S1_PIN,
        [
            (0, 1),
            (-35, 1),
            (35, 1),
            (-35, 1),
            (35, 1),
            (0, 1),
        ],
        label="S1 gripper spacing",
    )


def run_gripper_spacing_home() -> None:
    run_single_servo_sequence(
        S1_PIN,
        [(-30, 1)],
        label="S1 home/debug",
    )


def run_dual_servo_sync_cycle() -> None:
    run_synchronized_sequence(
        DUAL_SERVO_PINS,
        [
            (0, 1),
            (-90, 1),
            (90, 1),
            (-90, 1),
            (90, 1),
        ],
        label="S2/S3 sync",
    )


def run_four_finger_sync_cycle() -> None:
    run_synchronized_sequence(
        FOUR_FINGER_PINS,
        [
            (0, 3),
            (-60, 3),
            (70, 3),
            (-60, 3),
            (70, 3),
            (0, 3),
        ],
        settle_seconds=0.02,
        reset_before_move=True,
        label="S4-S7 sync",
    )
    print("All servos stopped safely.")


def run_single_servo_s6_cycle() -> None:
    run_single_servo_sequence(
        S6_PIN,
        [
            (0, 3),
            (-60, 3),
            (70, 3),
            (-60, 3),
            (70, 3),
            (0, 3),
        ],
        label="S6 cycle",
    )
    print("GPIO cleanup complete.")
