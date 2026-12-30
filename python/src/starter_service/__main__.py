"""Validate one item file and print it.

    python -m starter_service examples/item.json

Exit 0 when the item is valid, 2 when the file, the item or a setting is not.
"""
from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from pydantic import ValidationError

from starter_service.contracts import Item
from starter_service.settings import load_settings

EXIT_INVALID = 2

log = logging.getLogger("starter_service")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="starter_service", description="Validate one item file.")
    parser.add_argument("item", type=Path)
    args = parser.parse_args(argv)
    try:
        logging.basicConfig(level=load_settings().log_level)
        item = Item.model_validate_json(args.item.read_bytes())
    except (OSError, ValidationError) as err:
        print(f"invalid: {err}", file=sys.stderr)
        return EXIT_INVALID
    log.info("accepted item %s", item.id)
    print(item.model_dump_json(indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
