"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD close call for tomorrow: an exact
price level, an unambiguous direction, and the one flows catalyst
behind it, inside the 160-character gate.
"""

from pathlib import Path

CALL = (
    "BTC closes tomorrow at $48,620 through $47,500: Friday's $145.8M "
    "spot-ETF inflow absorbed the $316M long flush, leaving shorts as "
    "exit liquidity."
)


def check_gate(call: str) -> None:
    """Fail loudly if the call ever drifts outside the entry gate."""
    if ". " in call or not call.endswith("."):
        raise ValueError("call must be exactly one sentence")
    if "\n" in call or not 1 <= len(call) <= 160:
        raise ValueError(
            f"call must be one line of 1-160 chars, got {len(call)}"
        )
    if "$48,620" not in call:
        raise ValueError("call must name its exact close level")


def main() -> None:
    check_gate(CALL)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
