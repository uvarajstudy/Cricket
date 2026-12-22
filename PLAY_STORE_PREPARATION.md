# Cricket Hub — Google Play publishing preparation

Status: preparation draft only. No Android App Bundle has been built or uploaded, and no Play Console release has been submitted.

## Proposed release profile

- App name: Cricket Hub
- Website / PWA: https://uvarajstudy.github.io/Cricket/
- Web manifest: https://uvarajstudy.github.io/Cricket/manifest.webmanifest
- Android package ID (proposal; confirm before first Play Console app creation): com.uvarajstudy.crickethub
- Category: Sports
- Pricing: Free
- Distribution: Google Play, initial country availability to be selected in Play Console
- Packaging approach: Trusted Web Activity (TWA) using Bubblewrap
- Preferred upload format: Android App Bundle (.aab)
- Signing: Google Play App Signing; keep the upload keystore and passwords private and backed up

## Draft store listing

### Short description
Your global cricket directory for countries, teams, competitions, clubs, players and match records.

### Full description
Cricket Hub brings international and domestic cricket resources together in one mobile-friendly dashboard.

Explore:
- ICC member countries and cricket boards
- Men's and women's national team directories
- International tournaments and domestic competitions
- Country-level club cricket resources
- Player names indexed from available historical match archives
- Historical match records and cricket statistics resources
- Links to official cricket boards, score providers and match centres

Cricket Hub is an independent cricket information directory. Match coverage and player records depend on the availability of source datasets and official provider services. Live scores and complete worldwide club/player coverage are not guaranteed in every section.

### Listing assets still required
- 512 × 512 px high-resolution Play Store app icon (PNG)
- 1024 × 500 px feature graphic
- Phone screenshots showing real, working app screens
- Optional tablet screenshots if tablet support is advertised
- Public privacy-policy URL and a monitored developer contact email

## Technical release checklist

1. Confirm the permanent Android package ID before creating the Play Console app.
2. Validate the production PWA URL, manifest, icons, service worker, offline behavior and mobile navigation.
3. Build the Android TWA project with Bubblewrap from the production web manifest.
4. Generate a signed Android App Bundle (.aab).
5. Enrol in Play App Signing and securely retain the upload key.
6. Obtain the correct SHA-256 certificate fingerprint from Play Console App Integrity.
7. Publish the matching Digital Asset Links JSON at the origin's `.well-known/assetlinks.json`. This is required for verified full-screen TWA behavior.
8. Test the signed app on multiple Android screen sizes and Android versions.
9. Complete Play Console app content, target audience, content rating, Data safety, privacy policy, store listing and country availability declarations.
10. Upload to the permitted release track and submit for Google review.

## Important prerequisites / open items

- The account's eligibility for production without a closed test depends on account type and creation date. Personal accounts created after 13 November 2023 need a closed test with at least 12 continuously opted-in testers for 14 days before applying for production access. Older personal accounts and organization accounts are not subject to that specific new-account testing gate.
- Digital Asset Links cannot be completed until the final Android package ID and signing certificate SHA-256 fingerprint are known. The project is hosted under a GitHub Pages project path; the required association file must be reachable at the website origin's `/.well-known/assetlinks.json`, not merely under the app's `/Cricket/` path.
- The current web app is an information directory that uses bundled JSON datasets and links to external cricket providers. Before submission, verify every advertised feature works, avoid describing external links as integrated live feeds, and ensure the app offers sufficient value beyond a basic website wrapper.
- Privacy and Data safety declarations must describe the final app and any SDKs/services actually included. Do not claim that the app collects no data until the final packaged build and all hosting/provider behavior have been reviewed.
- Never commit signing keystores, passwords, Play service-account JSON keys, or other credentials to this public repository.

## Official references

- Google Play testing requirements: https://support.google.com/googleplay/android-developer/answer/14151465
- Google Play app release process: https://support.google.com/googleplay/android-developer/answer/9859348
- Trusted Web Activity quick start: https://developer.chrome.com/docs/android/trusted-web-activity/quick-start
- Bubblewrap CLI: https://github.com/GoogleChromeLabs/bubblewrap
- Digital Asset Links and signing keys: https://developer.chrome.com/docs/android/trusted-web-activity/android-for-web-devs
