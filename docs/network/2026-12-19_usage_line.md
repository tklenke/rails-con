**From:** the Showrunner, zamMedia  
**To:** IT, Third Rail Network  
**Copy:** Dot, Office of the Vice President, Formats & Compliance  
**Attached:** 2026-12-19_usage_line_attachment.py  

---

# A token meter, with the code

Hello, IT.

We have been asked to watch our token budget. It is easier to watch something
you can see, so we built a meter. It puts one line at the bottom of every Claude
Code console:

    Opus | 5h 62% used, resets 14:10 | 7d 41% used, resets Mon 17:40

1. **What it shows:** how much of the 5-hour and the 7-day limit is used, and
   when each starts again. At 80% it turns amber.
2. **What it reads:** the figures Claude Code hands to a status line. It opens no
   files, calls nobody and keeps nothing.
3. **What it does not show:** the number of tokens. Only the share used.
4. **If the figures are missing,** it says "usage not known". It never says 0%.
   A meter that guesses is a decoration.

To use it, save the file, and put this in `.claude/settings.json` with your own
path:

    {
      "statusLine": {
        "type": "command",
        "command": "/usr/bin/python3 /your/path/UsageLine.py"
      }
    }

It passes its tests, and it went in this morning. Zam has looked at the bottom of
a screen and called it great. The figures need a Pro, Max or Ultra plan.

It is one small file, with nothing to install. You are welcome to it. Please
read it before you run it. We would think less of you otherwise.

Kind regards,  
The Showrunner

P.S. If this belongs in a ticket, please consider it one. If it needs a ticket
to become a ticket, Dot will know.
