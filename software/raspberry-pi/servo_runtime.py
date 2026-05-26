"""Shared GPIO/PWM helpers for the Raspberry Pi servo scripts."""

from __future__ import annotations

import time
from collections.abc import Iterable, Mapping

import RPi.GPIO as GPIO

PWM_FREQUENCY = 50
PWM_PERIOD_MS = 20.0
MIN_ANGLE = -90.0
MAX_ANGLE = 90.0
NEUTRAL_PULSE_MS = 1.5
ANGLE_RANGE_PULSE_MS = 1.0


def clamp_angle(angle: float) -> float:
    """Clamp the requested servo angle to the supported range."""
    return max(MIN_ANGLE, min(MAX_ANGLE, angle))


def angle_to_duty_cycle(angle: float) -> float:
    """Convert a -90..90 angle into a 50 Hz PWM duty cycle."""
    pulse_width_ms = NEUTRAL_PULSE_MS + (clamp_angle(angle) / 90.0) * ANGLE_RANGE_PULSE_MS
    return (pulse_width_ms / PWM_PERIOD_MS) * 100.0


class ServoController:
    """Manage one or more servo PWM channels with consistent setup/cleanup."""

    def __init__(self, pins: Iterable[int], frequency: int = PWM_FREQUENCY) -> None:
        unique_pins = tuple(dict.fromkeys(pins))
        if not unique_pins:
            raise ValueError("At least one GPIO pin is required.")

        self.pins = unique_pins
        self.frequency = frequency

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(list(self.pins), GPIO.OUT)

        self._pwms: dict[int, GPIO.PWM] = {}
        for pin in self.pins:
            pwm = GPIO.PWM(pin, self.frequency)
            pwm.start(0)
            self._pwms[pin] = pwm

    def move(
        self,
        pin: int,
        angle: float,
        *,
        settle_seconds: float = 0.0,
        reset_before_move: bool = False,
    ) -> None:
        """Move one servo to a target angle."""
        self.move_many(
            {pin: angle},
            settle_seconds=settle_seconds,
            reset_before_move=reset_before_move,
        )

    def move_many(
        self,
        angles_by_pin: Mapping[int, float],
        *,
        settle_seconds: float = 0.0,
        reset_before_move: bool = False,
    ) -> None:
        """Move several servos in one step."""
        ordered_pins = tuple(angles_by_pin.keys())
        for pin in ordered_pins:
            if pin not in self._pwms:
                raise KeyError(f"GPIO{pin} was not initialized.")

        if reset_before_move:
            for pin in ordered_pins:
                self._pwms[pin].ChangeDutyCycle(0)
            if settle_seconds > 0:
                time.sleep(settle_seconds)

        for pin, angle in angles_by_pin.items():
            self._pwms[pin].ChangeDutyCycle(angle_to_duty_cycle(angle))

        if settle_seconds > 0:
            time.sleep(settle_seconds)

    def move_all(
        self,
        angle: float,
        *,
        settle_seconds: float = 0.0,
        reset_before_move: bool = False,
    ) -> None:
        """Move all initialized servos to the same angle."""
        self.move_many(
            {pin: angle for pin in self.pins},
            settle_seconds=settle_seconds,
            reset_before_move=reset_before_move,
        )

    @staticmethod
    def hold(seconds: float) -> None:
        """Keep the current position for the requested duration."""
        if seconds > 0:
            time.sleep(seconds)

    def cleanup(self) -> None:
        """Stop PWM output and release GPIO resources."""
        for pwm in self._pwms.values():
            pwm.stop()
        GPIO.cleanup()

    def __enter__(self) -> "ServoController":
        return self

    def __exit__(self, exc_type, exc, exc_tb) -> None:
        self.cleanup()
