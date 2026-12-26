# The wire

How official notices reach the site. One system, so nothing arrives as a bare link.

## What comes in

| Source | What we take | Rights |
|---|---|---|
| City of Ottawa news feed, `ottawa.ca/en/news.rss` | Title, date, link | Not open data. We show the city's title as its own words and link to its page. |
| National Capital Commission news page | Title, date, link | Read once an hour by our record. We link to its page. |
| Health Canada, Public Health Agency, Innovation Canada (home of the AI ministry), Statistics Canada feeds | Title, date, link | Read once an hour by our record. At most three of the eight cards. Announcements of coming announcements are left out, and only the Statistics Canada releases a household feels are kept. |
| Environment Canada city page | Name of each alert, time issued, link | Free with credit. Alert wording is never changed; we link to it. |
| City of Ottawa traffic feed | Each incident's text | Open data, free with credit. |

The city's feed also carries the full text of each notice. `wire-rules.js` reads it only to sort a notice
when the title gives no clue. It is never stored and never shown.

## What the system does by itself

1. **Sorts** each notice onto one of eight desks, by the words in its title (`wire-rules.js`).
2. **Pictures** it with that desk's tile from `tiles/`.
3. **Ranks** it: a notice with a word such as ban, closure, advisory or warning, less than two days old, goes first. Then newest first.
4. **Labels** it with the source and the day. Nothing else is added.

## What it never does

- It does not write, shorten or reword a notice. A Ledger story is written by a person and attached by hand
  (the `OURS` list in `wire.js`), and then the card shows "Read our version".
- It does not show a notice from anywhere but the official addresses listed in `wire-rules.js`.
- It does not guess. A notice it can't place goes to City hall.

## The eight desks

Each tile is one object, seen from above, on one ground colour, lit from the upper left. All eight are
rendered by one script with one light and one camera, so a new desk matches the rest.

| Desk | Object | Ground |
|---|---|---|
| Roads and transit | Traffic cone | Yellow |
| Weather | Umbrella | Ice blue |
| Health and safety | First-aid kit | Blush |
| City hall | Gavel | Cream |
| Garbage and recycling | Black box of paper | Green |
| Water and nature | Life ring | Navy |
| Community | House | Red |
| Arts and events | Drum | Ink |

## Where the list comes from, in order

1. The city's feed, read by the visitor's browser.
2. `wire.json` on the `wire` branch, written every hour by `.github/workflows/wire.yml`.
3. The copy saved in `snapshot.js`.

The note above the cards always says which one you are looking at.
