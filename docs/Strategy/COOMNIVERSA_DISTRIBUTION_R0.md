# CoOmniVersa distribution map (R0)

Where each publication goes once the release loop (COOMNIVERSA_RELEASE_R0.md) produces a numbered release. One source, many channels; every channel gets the same file and the same version number.

## Books (CoPip kids' book, the adult living ebook, essays, Godspawn parts when ready)

| Channel | Reach | Cost to readers | Status for CoPip | Account needed |
|---|---|---|---|---|
| GitHub Releases + cocivium.org downloads page | everyone, direct, always current | free | live (edition 1.5) | have |
| Kobo Writing Life | Kobo stores worldwide, Indigo/Rakuten | free | account under review (to ~Jan 5) | have |
| Amazon KDP | Amazon stores worldwide | US$0.99 (Amazon may price-match free) | draft ready; ID verification in Jan | have |
| Draft2Digital | Apple Books, Barnes & Noble, Tolino, libraries (OverDrive, Hoopla, BorrowBox), and more | free allowed | next | new (rick signs up) |
| Google Play Books Partner Center | Google Play Books | free allowed | next | new (rick signs up) |
| Internet Archive / Open Library | libraries, long-term preservation | free | next | can use CoCivium account |
| ISBN Canada (free) + Library and Archives Canada deposit | library catalogues, national record | n/a | optional, recommended | rick, as publisher |

Rules: one ISBN per format and edition if we use ISBNs; same title and author everywhere; AI disclosure answered honestly on every store; review panel before each numbered release; store uploads stay gated (a human clicks publish).

## FU (Ficus Unbound)

| Channel | What ships | Gate |
|---|---|---|
| GitHub Releases | source, checksums, release notes, receipts | green CI + review panel |
| Signed Windows installer (winget, Scoop) | local-first desktop build | CoGuardian sign-off; soft-quarantine defaults on |
| Python package (PyPI) or container image | kernel and tools | same |
| Hugging Face | any FU-owned models or datasets, with model cards | safety review first |
| Kids' mode | only with grown-up guidance, limited mode | separate review; never a chatbot that messages children |

FU rule from the game-first stack: release through gates, sandboxes before the open world, nothing auto-updates outside the user's control.

## Order of work

1. Now: GitHub (done). 2. Dec 28: Kobo. 3. Jan 5: Amazon (ID verification). 4. Q1 2027: Draft2Digital + Google Play (one sign-up session with rick), Internet Archive, optional ISBN. 5. With FU r1: FU channels and the adult book together, as the triple launch.

Each new edition then flows to every live channel in one pass, logged with a receipt per channel.
