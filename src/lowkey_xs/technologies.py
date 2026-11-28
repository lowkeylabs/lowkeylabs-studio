"""Provisional native laser identifier mappings."""

LASERS: dict[str, tuple[str, int]] = {
    "55@co2": ("co2", 55),
    "5@uv": ("uv", 5),
    "60@red": ("mopa", 60),
    "30@red": ("infrared", 30),
    "laser_blue_20W": ("diode", 20),
    "laser_blue_10W": ("diode", 10),
    "20@blue": ("diode", 20),
}
