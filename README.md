# World Cricket Hub

A zero-cost static cricket discovery app. No paid API subscription or API key is required.

## Included now

- ICC member directory dataset (111 members as stored in `data/icc-members.json`; verify current membership at the ICC source).
- Country-level national team and club discovery links.
- Starter directory of international and major domestic competitions.
- Free cricket data archive section linking to Cricsheet's downloadable historical match data.
- Live score links to ESPNcricinfo, Cricbuzz, ICC and KNCB.
- Men's and women's cricket coverage through the linked official sources and Cricsheet datasets.
- Responsive layout, app manifest and basic offline app shell.

## Free historical data

Cricsheet currently lists 23,646 matches with ball-by-ball data, 111 countries, 299 club teams and a people register of 19,066 entries. Its coverage includes international matches and a selection of domestic competitions, including men's and women's events. Data is downloadable in JSON, YAML, CSV and XML formats. Coverage is not universal; 388 matches are withheld according to Cricsheet's match-data page.

- Match coverage: https://cricsheet.org/matches/
- Downloads: https://cricsheet.org/downloads/
- Cricsheet project: https://cricsheet.org/

## Live data at zero cost

This app links to free-to-view public scoreboards rather than scraping or republishing their data. It does not claim to have an embedded, unified live score API. No unrestricted, reliable, zero-cost API covering every country, club, player, competition and live match was identified.

## Limitations

- Club directories and team/player pages link to official boards or public data sources; they are not yet a unified global database of every club or registered player.
- Historical ball-by-ball data is limited to Cricsheet's published competitions and coverage dates.
- Live score links open the provider's scoreboard; scores are not currently streamed into this app.
- A complete global live feed would require a data provider or permission-based integrations. This project will remain zero-cost unless you explicitly choose otherwise.

## Sources

- ICC members: https://www.icc-cricket.com/about/members/about-our-members
- Cricsheet: https://cricsheet.org/
- ESPNcricinfo: https://www.espncricinfo.com/
- Cricbuzz: https://www.cricbuzz.com/
- KNCB: https://kncb.nl/
- Open-source cricket data R package: https://github.com/robjhyndman/cricketdata

## Run locally

Serve the repository as a static website. The country directory loads `data/icc-members.json`.
