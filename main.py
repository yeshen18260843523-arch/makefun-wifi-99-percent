"""The router explains itself at ninety-nine percent.

A download is nearly home, the progress bar is basically celebrating,
and then the connection drops. This module lets the router deliver
its excuse in the calm, bureaucratic tone of a landlord who has
been waiting all month for exactly this moment.
"""

import os
from pathlib import Path

ROUTER_NOTICE = (
    "At 99% I remembered your download still owed me rent, so I kept "
    "the last megabyte as a security deposit."
)


class DownloadLandlord:
    """A router with a ledger, a long memory, and no remorse."""

    def statement(self) -> str:
        return ROUTER_NOTICE


def drop_the_connection() -> None:
    excuse = DownloadLandlord().statement()
    assert "\n" not in excuse and len(excuse) <= 180, (
        "router notice must fit on one eviction slip of 180 characters"
    )
    print(excuse)
    try:
        Path("/output").mkdir(parents=True, exist_ok=True)
        with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as ledger:
            ledger.write(excuse + "\n")
    except OSError:
        # Even when the output folder refuses service, the router's
        # notice has still been served on stdout.
        pass


if __name__ == "__main__":
    drop_the_connection()
