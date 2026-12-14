from pathlib import Path


# One blink, billed at the full morning rate: 94 characters, inside the 120 cap.
# Written as exact bytes with no trailing newline, per the kit gate.
entry = b"I woke at 6:30, blinked once, and it was 9:15. My eyelids charge 2 hours 45 minutes per blink."
output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(entry)
