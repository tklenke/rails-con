# ABOUTME: The line at the bottom of a console: how much of each usage limit is used, and when it resets.
# ABOUTME: Claude Code runs it as its status line, with the session as JSON on stdin; nothing else is shown.

import json
import sys
from datetime import datetime

# Each limit: its name in the JSON, its name on the line, and how its reset is written
LST_LIMITS = [("five_hour", "5h", "%H:%M"), ("seven_day", "7d", "%a %H:%M")]
INT_AMBER_FROM = 80
STR_AMBER = "\033[38;5;214m"
STR_PLAIN = "\033[0m"
STR_NOT_KNOWN = "usage not known"


def is_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def dict_in(dctOuter, strKey):
    """Returns the part of that name, or an empty one if it is missing or is something else."""
    xPart = dctOuter.get(strKey) if isinstance(dctOuter, dict) else None
    return xPart if isinstance(xPart, dict) else {}


def limit_part(dctLimit, strName, strFormat):
    """Returns what the line says of one limit: amber when it is nearly used up."""
    xUsed, xResets = dctLimit.get("used_percentage"), dctLimit.get("resets_at")
    if not is_number(xUsed):
        return f"{strName} not known"
    strPart = f"{strName} {round(xUsed)}% used"
    if is_number(xResets):
        strPart += f", resets {datetime.fromtimestamp(xResets):{strFormat}}"
    return f"{STR_AMBER}{strPart}{STR_PLAIN}" if round(xUsed) >= INT_AMBER_FROM else strPart


def line(dctSession):
    """Returns the line for a session as Claude Code describes it."""
    dctLimits = dict_in(dctSession, "rate_limits")
    if any(is_number(dict_in(dctLimits, s).get("used_percentage")) for s, _, _ in LST_LIMITS):
        lstParts = [limit_part(dict_in(dctLimits, strKey), strName, strFormat)
                    for strKey, strName, strFormat in LST_LIMITS]
    else:
        lstParts = [STR_NOT_KNOWN]
    strModel = dict_in(dctSession, "model").get("display_name")
    return " | ".join(([strModel] if isinstance(strModel, str) else []) + lstParts)


def main():
    try:
        dctSession = json.load(sys.stdin)
    except ValueError:
        dctSession = {}
    print(line(dctSession))
    return 0


if __name__ == "__main__":
    sys.exit(main())
