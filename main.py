import os

# Last words of a laptop at 1%: a will, a confession, and one warning.
# The charger gets the love, the history gets deleted,
# and Chrome's tab resurrection is the real horror to prevent.
# Revised: counted the tabs (47) so the dying wish lands as a number.
LINE = (
    "Tell my charger I loved it, delete my search history, and whatever "
    "you do — don't let Chrome reopen all 47 tabs."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
