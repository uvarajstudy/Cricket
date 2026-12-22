# World Cricket Hub

A responsive global cricket directory covering the International Cricket Council's member nations, national teams, domestic cricket discovery, competitions and links to trusted score/statistics providers.

## Current bundled data

- ICC member directory: 111 entries (12 Full Members and 99 Associate Members), based on the ICC Annual Report 2025–26 and the ICC's 15 July 2026 Mauritius admission announcement.
- Country membership category and regional grouping.
- Country cricket-board links where identified; otherwise the ICC members directory is linked.
- Starter directory of international and major domestic competitions.
- Source links for live scores, player statistics and rankings.

Sources:
- https://www.icc-cricket.com/about/members/about-our-members
- https://www.icc-cricket.com/media-releases/icc-board-approves-governance-membership-and-member-support-decisions

## Important data limitation

This static GitHub Pages app does not currently contain a licensed, complete global database of every club, player, career statistic, fixture, scorecard or ball-by-ball event. Those records cannot be truthfully generated from a country list or scraped indiscriminately from third-party websites.

To populate live fixtures, scorecards, player profiles, career statistics and historical results, connect a licensed cricket data provider. Sportmonks currently advertises cricket plans with 20+, 60+ and 100+ competition coverage, with live scores, ball-by-ball, scorecards, squads and player statistics. Confirm the provider's exact competition coverage before subscribing:
https://www.sportmonks.com/cricket-api/plans-pricing/

Other provider options include:
- Sportradar: https://developer.sportradar.com/cricket/reference/cricket-overview
- Goalserve: https://www.goalserve.com/en/sport-data-feeds/cricket-api/prices
- Entity Sport: https://www.entitysport.com/cricket-api/

## Secure integration required

Do not put a paid API key in `index.html`, a public JSON file, or client-side JavaScript. GitHub Pages is public and cannot keep API credentials secret. Use a server-side proxy or scheduled ingestion service, store credentials as server environment secrets, and publish only permitted response data to this repository.

## Run locally

Open `index.html` through a local static web server. The app fetches `data/icc-members.json` for the country directory.