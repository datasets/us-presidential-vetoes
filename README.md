Franklin Roosevelt vetoed 635 bills in 12 years, more than any other US president. The five presidents since 1993 have vetoed 86 between them in almost 34 years, fewer than Ulysses S. Grant did alone. This dataset lists every president since 1789 with their regular vetoes, pocket vetoes, how many Congress overrode, and vetoes per year in office.

## What stands out

- **Grover Cleveland was the fastest with the veto.** He turned down 414 bills in his first four years, about 100 a year, and 170 more in his second term.
- **The veto has almost gone out of use.** Presidents from Franklin Roosevelt to Gerald Ford averaged 28 a year. Since 1993 the average is under three.
- **Congress rarely wins.** It has overridden 112 of about 1,500 regular vetoes, or 1 in 14. A pocket veto can't be overridden.
- **Andrew Johnson is the exception.** Congress overrode 15 of his 21 regular vetoes, the most of any president.
- **Seven presidents never vetoed anything,** the last of them James Garfield in 1881.

## Data

- `data/vetoes-by-president.csv`: one row per presidency, with dates in office, regular and pocket vetoes, the total, the number overridden and vetoes per year in office. Cleveland and Trump have two rows each.

A regular veto sends a bill back to Congress, which can override it with a two-thirds vote in both houses. A pocket veto happens when Congress has adjourned and the president simply doesn't sign.

## Caveats

The House counts a few disputed cases, where George H. W. Bush, Bill Clinton, George W. Bush and Barack Obama withheld a signature during a short recess, by its own rules; its page explains each one. Counts for the sitting president are as of the last update.

## Source and licence

US House of Representatives, Office of the Historian and Office of Art and Archives, [Presidential Vetoes](https://history.house.gov/Institution/Presidential-Vetoes/Presidential-Vetoes/), retrieved 22 December 2026. A work of the US federal government, in the public domain in the United States. We added the dates in office and worked out vetoes per year.

## Upkeep

Updated monthly. A GitHub Actions job reads the House's table with `python3 scripts/build.py`, checks that the columns add up to the House's own totals, and commits. The figures quoted above are to December 2026.
