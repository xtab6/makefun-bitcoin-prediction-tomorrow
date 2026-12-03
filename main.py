"""Bitcoin Prediction Price Tomorrow — forecast for the close of 2026-12-06 (UTC).

Writes one short piece of text to /output/entry.txt: a specific Bitcoin
price in US dollars for the close of Sunday, December 6, 2026, plus the
reasoning behind that number and what would invalidate the call.
Stdlib only, no network, no input files.

Forecast (anchored on live prices at build time, 2026-12-04 ~05:15 WIB):
Bitcoin flushed from the December 2 close of $58,935 to a $50,855 low on
December 3-4, a ~13% one-day drop on the cryptography-scare panic that
left the daily RSI at 18. An exhausted selloff retraces half the flush:
(58,935 + 50,855) / 2 = 54,895, rounded to $54,900.
"""

import os

ENTRY = (
    "Bitcoin closes Sunday, December 6, 2026 at $54,900. "
    "The December 3-4 flush ran from the December 2 close of $58,935 to a "
    "$50,855 low \u2014 a 13% one-day drop on the cryptography-scare panic "
    "that left the daily RSI at 18 \u2014 and an exhausted selloff like that "
    "retraces half the flush, putting the Sunday close at the $54,900 "
    "halfway mark before Friday's US payrolls print sets a new direction. "
    "The call fails if Bitcoin closes a day below $50,855: that breaks the "
    "flush low and opens $49,800."
)


def main():
    os.makedirs("/output", exist_ok=True)
    # Clean only the contents of the output folder, never the folder itself.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if name != "entry.txt" and os.path.isfile(path):
            os.remove(path)
    # Write directly (never via tempfile + rename: mkstemp makes 0600 and
    # the mode survives the rename, and the grader reads /output as user
    # 65534, so entry.txt must be 0644 when the program exits).
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
