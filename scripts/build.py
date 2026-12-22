"""Build vetoes by US president since 1789 from the US House of Representatives' Presidential Vetoes table.

Writes data/vetoes-by-president.csv: one row per presidency (Cleveland and Trump have two each).
Standard library only. Run: python3 scripts/build.py
"""
import csv
import datetime
import html
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://history.house.gov/Institution/Presidential-Vetoes/Presidential-Vetoes/"
# Presidencies in order: surname, date the president took office. Each ends when the next begins.
TERMS = """Washington 1789-04-30|Adams 1797-03-04|Jefferson 1801-03-04|Madison 1809-03-04|Monroe 1817-03-04|Adams 1825-03-04
Jackson 1829-03-04|Buren 1837-03-04|Harrison 1841-03-04|Tyler 1841-04-04|Polk 1845-03-04|Taylor 1849-03-04|Fillmore 1850-07-09
Pierce 1853-03-04|Buchanan 1857-03-04|Lincoln 1861-03-04|Johnson 1865-04-15|Grant 1869-03-04|Hayes 1877-03-04|Garfield 1881-03-04
Arthur 1881-09-19|Cleveland 1885-03-04|Harrison 1889-03-04|Cleveland 1893-03-04|McKinley 1897-03-04|Roosevelt 1901-09-14
Taft 1909-03-04|Wilson 1913-03-04|Harding 1921-03-04|Coolidge 1923-08-02|Hoover 1929-03-04|Roosevelt 1933-03-04|Truman 1945-04-12
Eisenhower 1953-01-20|Kennedy 1961-01-20|Johnson 1963-11-22|Nixon 1969-01-20|Ford 1974-08-09|Carter 1977-01-20|Reagan 1981-01-20
Bush 1989-01-20|Clinton 1993-01-20|Bush 2001-01-20|Obama 2009-01-20|Trump 2017-01-20|Biden 2021-01-20|Trump 2025-01-20"""
# The House updates its table about once a year. Vetoes it does not list yet go here, for the sitting president only:
# (regular, pocket, overridden) including the missing ones, with the source. Once the House's own count reaches
# this many vetoes the House figures are used and this entry can go.
# 16 Dec 2026: H.R. 185 vetoed; overridden 17 Dec. American Presidency Project, data through 17 December 2026:
# https://www.presidency.ucsb.edu/statistics/data/presidential-vetoes
NEWER = {"number": 47, "counts": (3, 0, 1)}
HEAD = ["Congresses", "President", "Regular Vetoes", "Pocket Vetoes", "Total Vetoes", "Vetoes Overridden"]


def cells(tr):
    out = []
    for c in re.findall(r"<t[dh].*?</t[dh]>", tr, re.S):
        c = re.sub(r"<sup.*?</sup>", "", c, flags=re.S)
        out.append(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", c))).strip())
    return out


def num(s):
    return 0 if re.fullmatch(r"\.+", s) else int(s.replace(",", ""))


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "DataHub (+https://datahub.io)"})
    page = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
    table = re.search(r"<table.*?</table>", page, re.S).group(0)
    rows = [cells(tr) for tr in re.findall(r"<tr.*?</tr>", table, re.S)]
    assert rows[0] == HEAD, rows[0]
    total = rows[-1]
    assert total[0] == "Total", total
    terms = [t.rsplit(" ", 1) for t in re.split(r"[|\n]", TERMS)]
    body = rows[1:-1]
    assert len(body) == len(terms), f"{len(body)} presidencies on the page, {len(terms)} known: add the new president to TERMS"
    # The sitting president's rate runs to the start of the current month
    as_of = datetime.date.today().replace(day=1)
    out, added = [], [0, 0, 0, 0]
    for i, ((congresses, name, *counts), (surname, start)) in enumerate(zip(body, terms)):
        name = re.sub(r"\d+$", "", name).strip()  # footnote number
        assert surname in name, (surname, name)
        regular, pocket, both, overridden = map(num, counts)
        if NEWER["number"] == i + 1 and sum(NEWER["counts"][:2]) > both:
            new = (NEWER["counts"][0], NEWER["counts"][1], sum(NEWER["counts"][:2]), NEWER["counts"][2])
            added = [n - o for n, o in zip(new, (regular, pocket, both, overridden))]
            regular, pocket, both, overridden = new
        assert regular + pocket == both and overridden <= regular, (name, counts)
        end = terms[i + 1][1] if i + 1 < len(terms) else ""
        days = (datetime.date.fromisoformat(end) if end else as_of) - datetime.date.fromisoformat(start)
        out.append({"number": i + 1, "president": name, "took_office": start, "left_office": end,
                    "congresses": re.sub(r"\s*[–-]\s*", "-", congresses).replace("90st", "90th"), "regular_vetoes": regular, "pocket_vetoes": pocket,
                    "total_vetoes": both, "overridden": overridden, "vetoes_per_year": f"{both / (days.days / 365.25):.1f}"})
    for col, t, extra in zip(("regular_vetoes", "pocket_vetoes", "total_vetoes", "overridden"), total[2:], added):
        assert sum(r[col] for r in out) == num(t) + extra, (col, t)
    with open(ROOT / "data" / "vetoes-by-president.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(f"{len(out)} presidencies, {sum(r['total_vetoes'] for r in out)} vetoes, {sum(r['overridden'] for r in out)} overridden")


if __name__ == "__main__":
    main()
