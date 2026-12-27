# The Capital Ledger

A local newspaper for Ottawa. This is the design prototype: a front page, live traffic with a spoken bulletin, and sample stories.

To see it, open `index.html` in a browser. There is nothing to install.

- `index.html`: all pages and text
- `style.css`: layout, colour and type
- `live.js`: live roads, weather, map, cameras and the radio player
- `bulletin.js`: turns the live data into plain spoken lines
- `now.js`: "Ottawa, right now" on the front page: the clock, sunrise and sunset, live roads and weather, the newest official notices, tonight's events and the next deadlines (`DUE`, one line each)
- `snapshot.js`: saved data, shown only when the live feeds cannot be reached
- `images/`: 3D illustrations made for this paper

## Live data

- Roads and cameras: City of Ottawa, https://traffic.ottawa.ca/en/opendata, no key needed. The city asks developers who use camera images to register.
- Weather: Environment and Climate Change Canada, https://api.weather.gc.ca

- The morning figures: Senators scores, Atlantic standings and next games from the NHL's public feed, the policy rate and the US dollar from the Bank of Canada. `.github/workflows/day.yml` runs `day/build.mjs` three times each morning, because GitHub may start late, and keeps `day.json` on the `day` branch. `day.js` draws the Sports and Money pages from it. Headlines follow the numbers. If a source fails, the last good figures stay with their own date and the run shows as failed.
- Still typed by hand: the Charge and 67's tables (their leagues' feeds need a key), and the event list in `week.js`.
- `saved.js`, `day/saved.js` and `radio/saved/` are copies for when the live sources cannot be reached, as in a private preview. `node tools/save.mjs` refreshes them from the `day`, `radio` and `wire` branches.
- A sentence about a coming date can carry `data-until="2027-01-27"`; it leaves the page the day after.

## The private address

https://the-capital-ledger-git-live-jjackgulers-projects.vercel.app opens only for the owner, signed in to Vercel (Vercel Authentication on every deployment). It shows the `live` branch. The Vercel project is not linked to this repository, so a push does not deploy by itself: push to `live`, then create a preview deployment from that branch. Do not create a production deployment or turn the protection off without the owner's word.

## Sources and rights

- City road data and other City of Ottawa open data: free to reuse, also commercially, with credit, under the city's Open Data Licence.
- Environment Canada data: free to reuse with the credit "Data Source: Environment and Climate Change Canada". Weather alerts are shown as issued and never reworded.
- City news releases and web pages are not open data. We read them, report the facts in our own words, and link to the original. We do not copy their text or photos.
- City news feed: `https://ottawa.ca/en/news.rss`. The wire shows its titles and dates with links to the city's pages. The feed also carries the full text of each notice; we never show or store it. The rules are in `WIRE.md`.
- Ottawa Tourism photos and video: not used. They are free only for non-commercial promotion of the city, with credit, and may not be altered or changed with AI. A news site that carries ads needs written permission first.
- Archive photographs: the City of Ottawa Archives treats photographs taken before 1949 as public domain. Check each record's rights line and credit the archive.
- The almanac (`almanac.js`): one line per event, each with its source. Facts in our own words.
- Other news outlets are tips only. We do not take their wording, headlines or pictures.

## Pictures

- Every picture is labelled with a small grey line directly underneath it. No exceptions, on every page and in every share image.
- Two kinds. 3D renders made by the scripts in `tools/`, for anything that has to be counted or measured (the mugs, the desks, the crates). And everyday scenes made with Google's Gemini image model, for stories about daily life: `moving.jpg`, `lunchroom.jpg`, `desk1857.jpg`, `till.jpg`, `mail.jpg`, `bus.jpg`, `tap.jpg`, `platform.jpg`, `tracks.jpg`, `lot.jpg`, `table.jpg`.
- Objects and drawings from Google Flow: `skateway.webp` (a drawing) and `o-tap`, `o-printer`, `o-wax` (objects cut out by `tools/cut.py`). The text runs around them or inside them: see `tools/page1.py`.
- The label says how a picture was made: "Illustration: The Capital Ledger, made with AI" for anything from an image model, "Illustration: The Capital Ledger" for our 3D renders. Never "stock": a reader would take it for a real photograph.
- The footer tells readers how AI pictures are used. Keep it true: change it together with the pictures.
- Everyday scenes look used: window light, wear, things left lying around. No coloured studio backdrops and no advertising gloss. Nobody is in them, and there is no real place, brand, sign or readable word.
- New scenes are made in Google Flow, not on ElevenLabs.
- We never make or alter a picture of a real event, place or person so that it can pass for a photograph.

## Ledger Radio

Every 10 minutes from 5 a.m. to midnight, `.github/workflows/radio.yml` runs `radio/build.mjs`. It reads the live data, writes the bulletin, voices new lines and puts the result on the `radio` branch.

The voice is Kokoro, a free open model (Apache 2.0) that runs on the GitHub machine itself through `radio/voice.py`. It needs no key and spends no credits. If the live station cannot be reached, the page plays the recording in `radio/saved/`, line by line, and says when it was made. The page never uses the voice built into the listener’s phone.

A line is voiced once and reused. GitHub does not promise exact times: in December 2026 the job really ran every three to five hours. A bulletin up to 14 hours old is played with the time it was read; under 50 minutes it counts as on air. To use ElevenLabs instead, set the repository variable `RADIO_ENGINE` to `elevenlabs` and add the secret `ELEVENLABS_API_KEY`; `RADIO_DAILY_CHARS` then limits the spending. Never put a key in a file.

The headlines the radio reads are in `NEWS` in `bulletin.js`. Each has an end date and drops out on its own.

The stories are samples drafted with AI from the public reports linked under each one. No editor has reviewed them.

## Where the news comes from

Only public and official sources: city notices, council memos and minutes, the National Capital Commission, federal and provincial pages, open data, and a company's or charity's own statements. No story is built on another newsroom's reporting. If a fact has no public source, it does not run.

- `front.py` (in `tools/`) builds the front page and the City page: pictures keep their colour, words stand on white, and every story ends in "Read".
- Headlines are set in Source Serif 4 bold, chosen for open, legible figures.

## Stories that start with a question

`tools/asked.py` holds stories made from Statistics Canada, Health Canada and the federal AI register. The headline is a question a reader would ask. Every figure names its source inside the sentence, the way a newspaper does, and every story says how sure the source is and what is missing. The links are at the end.

- The mugs in `images/cups.jpg` are counted: 47 in all, 10 empty, 500 people to a mug (`tools/gifts.py`). If the figures change, the picture has to change.
- City unemployment rates are three-month averages with a wide margin. Never set one beside a national monthly rate without saying so.

## The drafting desk

`drafts/build.mjs` can turn a new official notice into a draft story. It is off. To turn it on, add an AI key as a repository secret named `ANTHROPIC_API_KEY` (Settings, Secrets and variables, Actions). It then runs twice each weekday, drafts at most three stories a run, and is billed to that key.

- Drafts go to the `drafts` branch. The website never reads that branch, so nothing appears until a person puts it there. The repository is public, so anyone can open the branch.
- Each draft is checked by rule: figures that are not in the notice, eight or more words copied in a row, a missing source, direct quotes. The findings are listed at the top.
- The checks do not find a wrong idea stated with a right number. A person has to read the source.

## The full paper (December 26)

Twelve sections: City, Near you, What's on, Sports, Traffic, Health, Schools, Business, Help, Guide, History, Cases.

- `week.js` holds the seven-day calendar: a dated list of events and a saved forecast, replaced by Environment Canada's live one when it answers. Past events drop off by date. Add an event as one line.
- It also runs the small pickers: area (remembered in the reader's browser), phone numbers, birth year.
- Standings, home games, school dates and flu figures were read on December 26 and do not update by themselves.
- The city notices in "In brief" are rewritten from the city's own newsroom, each with its link.
- `images/golf.jpg` and `images/crates.jpg` come from `tools/holes.py`. Every cover is labelled as an illustration.
- Nothing here has been reviewed by an editor, and nobody has been interviewed.

## The inside pages (December 26, afternoon)

- `tools/inner.py` and `tools/inner.css` build every section page: City, Politics, Money, Traffic, Sports, Health, Schools, Business, Near you, What's on, Guide and Help. Each is one white broadsheet page around one drawing, and prints its stories in full instead of sending the reader somewhere else.
- `images/d-*.webp` are the drawings, made with Gemini in Google Flow and labelled "AI illustration". The athletes are nobody in particular and wear plain kit: the paper has no rights to photographs of real players, or to team logos.
- `roads3d.js` is the traffic page: Ottawa's real roads, rivers and 402 tall buildings (`geo.js`) as a moving 3D model. three.js is in `vendor/` (MIT licence). The cars are decoration, not tracking. The cones and red beacons come from the city's live feed. If 3D is not available, the flat map is shown.
- Map data is from OpenStreetMap contributors under the Open Database Licence. The credit on the map has to stay.
- **Listen** tries Ledger Radio first. With no radio signal, the reader's own device reads the live bulletin aloud, at no cost, and the map flies to each place as it is named.
- Scores, standings, House of Commons seats and votes, the policy rate and the exchange rate were read by hand on December 26. They do not update by themselves yet.

## The inside pages, block by block

Every section page is built from `tb()` blocks in `tools/inner.py`: the topic and one plain sentence about it on the left, then a headline, the story and one picture. The most important block comes first. "On this page" lists them.

## On this day

`archive.js` opens a dated photograph for today, or the closest date before it. The 54 photographs are by Edwin Lester Brittain of Ottawa (Canadian Museum of History, CC BY-SA 4.0). The copies are in `archive/`, whole and unretouched, with the credit, record number and licence under each. To add one, add a line to `tools/archive-captions.txt` and `tools/archive-paths.txt`. Captions are in our own words, from the photographer's notes.

## Photographs

Real photographs come from Wikimedia Commons, under licences that allow use with credit. `photos/list.tsv` names each file and its address; when that list changes, `.github/workflows/photos.yml` copies what is missing into `photos/` and `archive/`. The photographer, date, licence and link are in `PH` in `tools/inner.py`, and the page prints them under every picture and again under "Photo credits" in the footer. Only use a file whose Commons page states a free licence.
