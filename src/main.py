"""Top-level entry point for the VirtualCardGen CLI."""

from __future__ import annotations

from virtual_card.cli import main as _cli_main


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(_cli_main())
