<!-- lawwatch: written from data/checks by the check trail; edit the records, not this page -->

# Monitoring: what is read and what came of it

[Malti](README.md)

How global-law monitors every country: [global-law monitoring/](https://github.com/lexifina/global-law/tree/main/monitoring). This page is the same for Malta only: every time an official source is read, when, and what came of it (acts added, changed and removed). The machine-readable form is [data/checks/](../data/checks/) (JSON Lines, schema `lexifina-check/1`), in `git log` as `Kind: check` commits, and month by month in [checks/](checks/).

**Last check:** 2026-12-23 05:26 UTC, Government Gazette: Acts and Legal Notices (as listed on legislation.mt): 17 addresses read; 0 added, 6 changed, 0 removed; changes found; 17 not published, 0 of them with no reason. Flags: `audit-disagrees`.

## Sources

| Source | Folders | How often | Last successful check | Last result | State |
| --- | --- | --- | --- | --- | --- |
| [legislation.mt: Laws of Malta (Chapters and subsidiary legislation)](https://legislation.mt/Legislation) | `cap/`, `sl/`, `laws.csv` | daily | 2026-12-23 05:25 UTC | changes found | watched: the English consolidated versions are compared, as this repository holds the English text |
| [Government Gazette: Acts and Legal Notices (as listed on legislation.mt)](https://legislation.mt/eli/eli-update-feed.atom) | `cap/`, `sl/` | daily | 2026-12-23 05:26 UTC | changes found | watched: the Gazette's own site (gov.mt) answers automated readers with a browser challenge, so its Acts and Legal Notices are read on legislation.mt; their changes reach this repository through legislation.mt's consolidated versions |

## The last 30 days

| Started (UTC) | Source | Read | Added | Changed | Removed | Not published (no reason) | Result | Commits |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| [2026-12-23 05:25](checks/2026-12.md#mt-gazette-20261223t052532z) | gazette | 17 | 0 | 6 | 0 | 17 (0) | changes found `audit-disagrees` | — |
| [2026-12-23 05:05](checks/2026-12.md#mt-legislation-mt-20261223t050525z) | legislation-mt | 748 | 0 | 6 | 0 | 39 (0) | changes found `audit-disagrees` | [7](https://github.com/lexifina/malta-law/compare/548d537d46f0...f02ac5b108ba) |
| [2026-12-22 05:25](checks/2026-12.md#mt-gazette-20261222t052546z) | gazette | 15 | 0 | 0 | 0 | 18 (0) | no change `audit-disagrees` | — |
| [2026-12-22 05:05](checks/2026-12.md#mt-legislation-mt-20261222t050524z) | legislation-mt | 725 | 0 | 0 | 0 | 39 (0) | no change `audit-disagrees` | — |
| [2026-12-21 05:24](checks/2026-12.md#mt-gazette-20261221t052413z) | gazette | 3 | 0 | 0 | 0 | 18 (0) | no change `audit-disagrees` | — |
| [2026-12-21 05:05](checks/2026-12.md#mt-legislation-mt-20261221t050508z) | legislation-mt | 725 | 0 | 0 | 0 | 39 (0) | no change `audit-disagrees` | — |
| [2026-12-20 05:24](checks/2026-12.md#mt-gazette-20261220t052407z) | gazette | 16 | 0 | 0 | 0 | 18 (0) | no change `audit-disagrees` | — |
| [2026-12-20 05:05](checks/2026-12.md#mt-legislation-mt-20261220t050510z) | legislation-mt | 725 | 0 | 0 | 0 | 39 (0) | no change `audit-disagrees` | — |
| [2026-12-19 05:29](checks/2026-12.md#mt-gazette-20261219t052954z) | gazette | 17 | 0 | 1 | 0 | 18 (0) | changes found `audit-disagrees` | — |
| [2026-12-19 05:08](checks/2026-12.md#mt-legislation-mt-20261219t050848z) | legislation-mt | 734 | 0 | 3 | 0 | 39 (0) | changes found `audit-disagrees` | [3](https://github.com/lexifina/malta-law/compare/972e6063f94e...aa7ea583cf4c) |
| [2026-12-18 05:27](checks/2026-12.md#mt-gazette-20261218t052734z) | gazette | 13 | 0 | 1 | 0 | 18 (0) | changes found `verify-differ` `audit-disagrees` | — |
| [2026-12-18 05:06](checks/2026-12.md#mt-legislation-mt-20261218t050611z) | legislation-mt | 742 | 0 | 6 | 0 | 39 (0) | changes found `audit-disagrees` | [8](https://github.com/lexifina/malta-law/compare/0e1a39c33988...6c5eda3f4abc) |
| [2026-12-17 05:27](checks/2026-12.md#mt-gazette-20261217t052749z) | gazette | 14 | 3 | 0 | 0 | 19 (0) | changes found `verify-differ` `audit-disagrees` | — |
| [2026-12-17 05:06](checks/2026-12.md#mt-legislation-mt-20261217t050644z) | legislation-mt | 735 | 0 | 3 | 0 | 39 (0) | changes found `audit-disagrees` | [2](https://github.com/lexifina/malta-law/compare/c09b8bc3a261...624710a2722c) |
| [2026-12-16 05:26](checks/2026-12.md#mt-gazette-20261216t052628z) | gazette | 17 | 0 | 5 | 0 | 20 (0) | changes found `audit-disagrees` | — |
| [2026-12-16 05:06](checks/2026-12.md#mt-legislation-mt-20261216t050657z) | legislation-mt | 731 | 1 | 1 | 0 | 39 (0) | changes found `audit-disagrees` | [3](https://github.com/lexifina/malta-law/compare/42ad97751e8c...710c1607cbd8) |
| [2026-12-15 06:29](checks/2026-12.md#mt-gazette-20261215t062918z) | gazette | 8 | 0 | 0 | 0 | 19 (0) | no change `audit-disagrees` | — |
| [2026-12-15 05:06](checks/2026-12.md#mt-legislation-mt-20261215t050656z) | legislation-mt | 737 | 0 | 0 | 0 | 39 (0) | no change `audit-disagrees` | — |
| [2026-12-14 05:25](checks/2026-12.md#mt-gazette-20261214t052500z) | gazette | 2 | 0 | 0 | 0 | 19 (0) | no change `audit-disagrees` | — |
| [2026-12-14 05:06](checks/2026-12.md#mt-legislation-mt-20261214t050626z) | legislation-mt | 726 | 0 | 0 | 0 | 39 (0) | no change `audit-disagrees` | — |
| [2026-12-13 05:26](checks/2026-12.md#mt-gazette-20261213t052619z) | gazette | 11 | 1 | 2 | 0 | 19 (0) | changes found `audit-disagrees` | — |
| [2026-12-13 05:07](checks/2026-12.md#mt-legislation-mt-20261213t050702z) | legislation-mt | 733 | 0 | 2 | 0 | 39 (0) | changes found `audit-disagrees` | [4](https://github.com/lexifina/malta-law/compare/1f6ce69618a3...13bc4a6562b3) |
| [2026-12-12 05:27](checks/2026-12.md#mt-gazette-20261212t052754z) | gazette | 11 | 0 | 4 | 0 | 21 (0) | changes found `audit-disagrees` | — |
| [2026-12-12 05:07](checks/2026-12.md#mt-legislation-mt-20261212t050717z) | legislation-mt | 743 | 0 | 4 | 0 | 39 (0) | changes found `audit-disagrees` | [7](https://github.com/lexifina/malta-law/compare/8893b0f7ac6a...a73ba814fe55) |
| [2026-12-11 05:26](checks/2026-12.md#mt-gazette-20261211t052639z) | gazette | 7 | 0 | 0 | 0 | 25 (0) | no change `audit-disagrees` | — |
| [2026-12-11 05:07](checks/2026-12.md#mt-legislation-mt-20261211t050719z) | legislation-mt | 726 | 0 | 0 | 0 | 39 (0) | no change `verify-differ` `audit-disagrees` | — |
| [2026-12-10 05:26](checks/2026-12.md#mt-gazette-20261210t052638z) | gazette | 7 | 0 | 0 | 0 | 25 (0) | no change `audit-disagrees` | — |
| [2026-12-10 05:07](checks/2026-12.md#mt-legislation-mt-20261210t050718z) | legislation-mt | 725 | 0 | 0 | 0 | 39 (0) | no change `audit-disagrees` | — |
| [2026-12-09 15:26](checks/2026-12.md#mt-gazette-20261209t152623z) | gazette | 6 | 0 | 0 | 0 | 25 (0) | no change `audit-disagrees` | — |
| [2026-12-09 15:02](checks/2026-12.md#mt-legislation-mt-20261209t150230z) | legislation-mt | 726 | 0 | 0 | 0 | 39 (0) | no change `audit-disagrees` | — |
| [2026-12-08 05:27](checks/2026-12.md#mt-gazette-20261208t052750z) | gazette | 6 | 0 | 0 | 0 | 25 (0) | no change `audit-disagrees` | — |
| [2026-12-08 05:08](checks/2026-12.md#mt-legislation-mt-20261208t050813z) | legislation-mt | 727 | 0 | 0 | 0 | 39 (0) | no change `audit-disagrees` | — |
| [2026-12-07 05:26](checks/2026-12.md#mt-gazette-20261207t052654z) | gazette | 7 | 0 | 0 | 0 | 25 (0) | no change `audit-disagrees` | — |
| [2026-12-07 05:07](checks/2026-12.md#mt-legislation-mt-20261207t050752z) | legislation-mt | 727 | 0 | 0 | 0 | 39 (0) | no change `audit-disagrees` | — |
| [2026-12-06 05:40](checks/2026-12.md#mt-gazette-20261206t054025z) | gazette | 17 | 5 | 5 | 0 | 25 (0) | changes found `audit-disagrees` | — |
| [2026-12-06 05:12](checks/2026-12.md#mt-legislation-mt-20261206t051242z) | legislation-mt | 747 | 0 | 7 | 0 | 39 (0) | changes found `audit-disagrees` | [7](https://github.com/lexifina/malta-law/compare/bdd986dae571...c7ce4848e553) |
| [2026-12-05 05:32](checks/2026-12.md#mt-gazette-20261205t053248z) | gazette | 46 | 0 | 15 | 0 | 28 (0) | changes found `audit-disagrees` | — |
| [2026-12-05 05:10](checks/2026-12.md#mt-legislation-mt-20261205t051048z) | legislation-mt | 773 | 5 | 12 | 0 | 39 (0) | changes found | [18](https://github.com/lexifina/malta-law/compare/568faa7aa69a...b92aab2db7b2) |
| [2026-12-04 05:25](checks/2026-12.md#mt-gazette-20261204t052523z) | gazette | 3 | 0 | 0 | 0 | 37 (0) | no change | — |
| [2026-12-04 05:06](checks/2026-12.md#mt-legislation-mt-20261204t050645z) | legislation-mt | 724 | 0 | 0 | 0 | 39 (0) | no change | — |
| [2026-12-03 05:25](checks/2026-12.md#mt-gazette-20261203t052545z) | gazette | 10 | 7 | 0 | 0 | 37 (0) | changes found | — |
| [2026-12-03 05:06](checks/2026-12.md#mt-legislation-mt-20261203t050645z) | legislation-mt | 724 | 0 | 0 | 0 | 39 (0) | no change | — |
| [2026-12-02 05:26](checks/2026-12.md#mt-gazette-20261202t052612z) | gazette | 9 | 0 | 0 | 0 | 37 (0) | no change | — |
| [2026-12-02 05:07](checks/2026-12.md#mt-legislation-mt-20261202t050714z) | legislation-mt | 724 | 0 | 0 | 0 | 39 (0) | no change | — |
| [2026-12-01 05:26](checks/2026-12.md#mt-gazette-20261201t052609z) | gazette | 3 | 0 | 0 | 0 | 30 (0) | no change | — |
| [2026-12-01 05:07](checks/2026-12.md#mt-legislation-mt-20261201t050714z) | legislation-mt | 724 | 0 | 0 | 0 | 39 (0) | no change | — |
| [2026-11-30 05:25](checks/2026-11.md#mt-gazette-20261130t052526z) | gazette | 3 | 0 | 0 | 0 | 30 (0) | no change | — |
| [2026-11-30 05:06](checks/2026-11.md#mt-legislation-mt-20261130t050626z) | legislation-mt | 726 | 0 | 0 | 0 | 39 (0) | changes found | [2](https://github.com/lexifina/malta-law/compare/8417aa29a51f...f6fdad135827) |
| [2026-11-29 05:27](checks/2026-11.md#mt-gazette-20261129t052700z) | gazette | 18 | 12 | 3 | 0 | 30 (0) | changes found | — |
| [2026-11-29 05:07](checks/2026-11.md#mt-legislation-mt-20261129t050756z) | legislation-mt | 731 | 3 | 1 | 0 | 39 (0) | changes found `verify-differ` | [4](https://github.com/lexifina/malta-law/compare/aa1cbc6c7903...6edb076f3dd4) |
| [2026-11-28 05:25](checks/2026-11.md#mt-gazette-20261128t052511z) | gazette | 15 | 0 | 0 | 0 | 31 (0) | no change | — |
| [2026-11-28 05:05](checks/2026-11.md#mt-legislation-mt-20261128t050522z) | legislation-mt | 728 | 0 | 4 | 0 | 39 (0) | changes found | — |
| [2026-11-27 05:24](checks/2026-11.md#mt-gazette-20261127t052425z) | gazette | 6 | 0 | 2 | 0 | 21 (0) | changes found | — |
| [2026-11-27 05:04](checks/2026-11.md#mt-legislation-mt-20261127t050436z) | legislation-mt | 736 | 0 | 2 | 0 | 39 (0) | changes found `audit-disagrees` | [3](https://github.com/lexifina/malta-law/compare/66cdde84d4d3...4e697d58c954) |
| [2026-11-26 05:30](checks/2026-11.md#mt-gazette-20261126t053054z) | gazette | 9 | 0 | 3 | 0 | 23 (0) | changes found `audit-disagrees` | — |
| [2026-11-26 05:10](checks/2026-11.md#mt-legislation-mt-20261126t051013z) | legislation-mt | 743 | 0 | 4 | 0 | 39 (0) | changes found `audit-disagrees` | [4](https://github.com/lexifina/malta-law/compare/e13476ca3660...8af0d6bd6cc1) |
| [2026-11-25 05:27](checks/2026-11.md#mt-gazette-20261125t052755z) | gazette | 5 | 0 | 0 | 0 | 26 (0) | no change `audit-disagrees` | — |
| [2026-11-25 05:08](checks/2026-11.md#mt-legislation-mt-20261125t050821z) | legislation-mt | 729 | 0 | 0 | 0 | 39 (0) | no change `audit-disagrees` | — |
| [2026-11-24 00:25](checks/2026-11.md#mt-gazette-20261124t002526z) | gazette | 6 | 0 | 0 | 0 | 26 (0) | no change `audit-disagrees` | — |
| [2026-11-24 00:04](checks/2026-11.md#mt-legislation-mt-20261124t000443z) | legislation-mt | 739 | 0 | 0 | 0 | 41 (0) | changes found `audit-disagrees` | [3](https://github.com/lexifina/malta-law/compare/08a837235d8b...f910a6a07ddd) |
| [2026-11-24 00:04](checks/2026-11.md#mt-gazette-20261124t000420z) | gazette | 2 | 0 | 0 | 0 | 26 (0) | no change `audit-disagrees` | — |
| [2026-11-23 21:43](checks/2026-11.md#mt-legislation-mt-20261123t214330z) | legislation-mt | 5068 | 0 | 0 | 0 | 39 (0) | no change `verify-differ` `audit-disagrees` | — |
| [2026-11-23 21:42](checks/2026-11.md#mt-gazette-20261123t214212z) | gazette | 6 | 0 | 0 | 0 | 26 (0) | no change `audit-disagrees` | — |
| [2026-11-23 21:35](checks/2026-11.md#mt-legislation-mt-20261123t213542z) | legislation-mt | 233 | 0 | 0 | 0 | 39 (0) | the check failed | — |
| [2026-11-23 21:32](checks/2026-11.md#mt-gazette-20261123t213228z) | gazette | 9 | 0 | 0 | 0 | 26 (0) | no change `audit-disagrees` | — |
| [2026-11-23 21:21](checks/2026-11.md#mt-legislation-mt-20261123t212128z) | legislation-mt | 393 | 0 | 0 | 0 | 39 (0) | no change | [41](https://github.com/lexifina/malta-law/compare/5b4cb29d6cc1...ecedd7b51065) |
| [2026-11-23 09:52](checks/2026-11.md#mt-gazette-20261123t095225z) | gazette | 84 | 0 | 0 | 0 | 70 (0) | no change `publish-lag` | — |

## Check it yourself

```
python tools/checktrail.py                      # the latest check of every source
python tools/checktrail.py --day 2026-11-23     # every check of a day
python tools/checktrail.py --act <id>           # when an act was seen and published
git log --grep='^Kind: check' --format='%ci %s'  # the checks in the history
```

Only the official publication has legal force; the texts here are copies for reading and searching.
