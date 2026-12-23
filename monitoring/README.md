<!-- lawwatch: written from data/checks by the check trail; edit the records, not this page -->

# Monitoraġġ: x’jinqara u x’ħareġ minnu

[English](README.en.md)

Kif global-law jimmonitorja kull pajjiż: [global-law monitoring/](https://github.com/lexifina/global-law/tree/main/monitoring). Din il-paġna hija l-istess għal Malta biss: kull darba li jinqara sors uffiċjali, meta, u x’ħareġ minnu (liġijiet miżjuda, mibdula u mneħħija). Il-forma li tinqara mill-magni hija [data/checks/](../data/checks/) (JSON Lines, skema `lexifina-check/1`), f’`git log` bħala commits `Kind: check`, u xahar b’xahar f’[checks/](checks/).

**L-aħħar verifika:** 2026-12-23 05:26 UTC, Gazzetta tal-Gvern: Atti u Avviżi Legali (kif elenkati fuq legislation.mt): indirizzi moqrija: 17; 0 miżjuda, 6 mibdula, 0 imneħħija; instabu bidliet; mhux ippubblikati: 17, minnhom mingħajr raġuni: 0. Twissijiet: `audit-disagrees`.

## Sorsi

| Sors | Folders | Kemm-il darba | L-aħħar verifika li rnexxiet | L-aħħar riżultat | Stat |
| --- | --- | --- | --- | --- | --- |
| [legislation.mt: Liġijiet ta’ Malta (Kapitli u leġiżlazzjoni sussidjarja)](https://legislation.mt/Legislation) | `cap/`, `sl/`, `laws.csv` | kuljum | 2026-12-23 05:25 UTC | instabu bidliet | taħt osservazzjoni: jitqabblu l-verżjonijiet konsolidati bl-Ingliż, għax dan ir-repożitorju għandu t-test Ingliż |
| [Gazzetta tal-Gvern: Atti u Avviżi Legali (kif elenkati fuq legislation.mt)](https://legislation.mt/eli/eli-update-feed.atom) | `cap/`, `sl/` | kuljum | 2026-12-23 05:26 UTC | instabu bidliet | taħt osservazzjoni: is-sit tal-Gazzetta stess (gov.mt) iwieġeb lill-qarrejja awtomatiċi bi sfida tal-browser, għalhekk l-Atti u l-Avviżi Legali tagħha jinqraw fuq legislation.mt; il-bidliet tagħhom jaslu f’dan ir-repożitorju permezz tal-verżjonijiet konsolidati ta’ legislation.mt |

## L-aħħar 30 jum

| Bdiet (UTC) | Sors | Moqrija | Miżjuda | Mibdula | Imneħħija | Mhux ippubblikati (mingħajr raġuni) | Riżultat | Commits |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| [2026-12-23 05:25](checks/2026-12.md#mt-gazette-20261223t052532z) | gazette | 17 | 0 | 6 | 0 | 17 (0) | instabu bidliet `audit-disagrees` | — |
| [2026-12-23 05:05](checks/2026-12.md#mt-legislation-mt-20261223t050525z) | legislation-mt | 748 | 0 | 6 | 0 | 39 (0) | instabu bidliet `audit-disagrees` | [7](https://github.com/lexifina/malta-law/compare/548d537d46f0...f02ac5b108ba) |
| [2026-12-22 05:25](checks/2026-12.md#mt-gazette-20261222t052546z) | gazette | 15 | 0 | 0 | 0 | 18 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-22 05:05](checks/2026-12.md#mt-legislation-mt-20261222t050524z) | legislation-mt | 725 | 0 | 0 | 0 | 39 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-21 05:24](checks/2026-12.md#mt-gazette-20261221t052413z) | gazette | 3 | 0 | 0 | 0 | 18 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-21 05:05](checks/2026-12.md#mt-legislation-mt-20261221t050508z) | legislation-mt | 725 | 0 | 0 | 0 | 39 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-20 05:24](checks/2026-12.md#mt-gazette-20261220t052407z) | gazette | 16 | 0 | 0 | 0 | 18 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-20 05:05](checks/2026-12.md#mt-legislation-mt-20261220t050510z) | legislation-mt | 725 | 0 | 0 | 0 | 39 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-19 05:29](checks/2026-12.md#mt-gazette-20261219t052954z) | gazette | 17 | 0 | 1 | 0 | 18 (0) | instabu bidliet `audit-disagrees` | — |
| [2026-12-19 05:08](checks/2026-12.md#mt-legislation-mt-20261219t050848z) | legislation-mt | 734 | 0 | 3 | 0 | 39 (0) | instabu bidliet `audit-disagrees` | [3](https://github.com/lexifina/malta-law/compare/972e6063f94e...aa7ea583cf4c) |
| [2026-12-18 05:27](checks/2026-12.md#mt-gazette-20261218t052734z) | gazette | 13 | 0 | 1 | 0 | 18 (0) | instabu bidliet `verify-differ` `audit-disagrees` | — |
| [2026-12-18 05:06](checks/2026-12.md#mt-legislation-mt-20261218t050611z) | legislation-mt | 742 | 0 | 6 | 0 | 39 (0) | instabu bidliet `audit-disagrees` | [8](https://github.com/lexifina/malta-law/compare/0e1a39c33988...6c5eda3f4abc) |
| [2026-12-17 05:27](checks/2026-12.md#mt-gazette-20261217t052749z) | gazette | 14 | 3 | 0 | 0 | 19 (0) | instabu bidliet `verify-differ` `audit-disagrees` | — |
| [2026-12-17 05:06](checks/2026-12.md#mt-legislation-mt-20261217t050644z) | legislation-mt | 735 | 0 | 3 | 0 | 39 (0) | instabu bidliet `audit-disagrees` | [2](https://github.com/lexifina/malta-law/compare/c09b8bc3a261...624710a2722c) |
| [2026-12-16 05:26](checks/2026-12.md#mt-gazette-20261216t052628z) | gazette | 17 | 0 | 5 | 0 | 20 (0) | instabu bidliet `audit-disagrees` | — |
| [2026-12-16 05:06](checks/2026-12.md#mt-legislation-mt-20261216t050657z) | legislation-mt | 731 | 1 | 1 | 0 | 39 (0) | instabu bidliet `audit-disagrees` | [3](https://github.com/lexifina/malta-law/compare/42ad97751e8c...710c1607cbd8) |
| [2026-12-15 06:29](checks/2026-12.md#mt-gazette-20261215t062918z) | gazette | 8 | 0 | 0 | 0 | 19 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-15 05:06](checks/2026-12.md#mt-legislation-mt-20261215t050656z) | legislation-mt | 737 | 0 | 0 | 0 | 39 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-14 05:25](checks/2026-12.md#mt-gazette-20261214t052500z) | gazette | 2 | 0 | 0 | 0 | 19 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-14 05:06](checks/2026-12.md#mt-legislation-mt-20261214t050626z) | legislation-mt | 726 | 0 | 0 | 0 | 39 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-13 05:26](checks/2026-12.md#mt-gazette-20261213t052619z) | gazette | 11 | 1 | 2 | 0 | 19 (0) | instabu bidliet `audit-disagrees` | — |
| [2026-12-13 05:07](checks/2026-12.md#mt-legislation-mt-20261213t050702z) | legislation-mt | 733 | 0 | 2 | 0 | 39 (0) | instabu bidliet `audit-disagrees` | [4](https://github.com/lexifina/malta-law/compare/1f6ce69618a3...13bc4a6562b3) |
| [2026-12-12 05:27](checks/2026-12.md#mt-gazette-20261212t052754z) | gazette | 11 | 0 | 4 | 0 | 21 (0) | instabu bidliet `audit-disagrees` | — |
| [2026-12-12 05:07](checks/2026-12.md#mt-legislation-mt-20261212t050717z) | legislation-mt | 743 | 0 | 4 | 0 | 39 (0) | instabu bidliet `audit-disagrees` | [7](https://github.com/lexifina/malta-law/compare/8893b0f7ac6a...a73ba814fe55) |
| [2026-12-11 05:26](checks/2026-12.md#mt-gazette-20261211t052639z) | gazette | 7 | 0 | 0 | 0 | 25 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-11 05:07](checks/2026-12.md#mt-legislation-mt-20261211t050719z) | legislation-mt | 726 | 0 | 0 | 0 | 39 (0) | l-ebda bidla `verify-differ` `audit-disagrees` | — |
| [2026-12-10 05:26](checks/2026-12.md#mt-gazette-20261210t052638z) | gazette | 7 | 0 | 0 | 0 | 25 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-10 05:07](checks/2026-12.md#mt-legislation-mt-20261210t050718z) | legislation-mt | 725 | 0 | 0 | 0 | 39 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-09 15:26](checks/2026-12.md#mt-gazette-20261209t152623z) | gazette | 6 | 0 | 0 | 0 | 25 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-09 15:02](checks/2026-12.md#mt-legislation-mt-20261209t150230z) | legislation-mt | 726 | 0 | 0 | 0 | 39 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-08 05:27](checks/2026-12.md#mt-gazette-20261208t052750z) | gazette | 6 | 0 | 0 | 0 | 25 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-08 05:08](checks/2026-12.md#mt-legislation-mt-20261208t050813z) | legislation-mt | 727 | 0 | 0 | 0 | 39 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-07 05:26](checks/2026-12.md#mt-gazette-20261207t052654z) | gazette | 7 | 0 | 0 | 0 | 25 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-07 05:07](checks/2026-12.md#mt-legislation-mt-20261207t050752z) | legislation-mt | 727 | 0 | 0 | 0 | 39 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-12-06 05:40](checks/2026-12.md#mt-gazette-20261206t054025z) | gazette | 17 | 5 | 5 | 0 | 25 (0) | instabu bidliet `audit-disagrees` | — |
| [2026-12-06 05:12](checks/2026-12.md#mt-legislation-mt-20261206t051242z) | legislation-mt | 747 | 0 | 7 | 0 | 39 (0) | instabu bidliet `audit-disagrees` | [7](https://github.com/lexifina/malta-law/compare/bdd986dae571...c7ce4848e553) |
| [2026-12-05 05:32](checks/2026-12.md#mt-gazette-20261205t053248z) | gazette | 46 | 0 | 15 | 0 | 28 (0) | instabu bidliet `audit-disagrees` | — |
| [2026-12-05 05:10](checks/2026-12.md#mt-legislation-mt-20261205t051048z) | legislation-mt | 773 | 5 | 12 | 0 | 39 (0) | instabu bidliet | [18](https://github.com/lexifina/malta-law/compare/568faa7aa69a...b92aab2db7b2) |
| [2026-12-04 05:25](checks/2026-12.md#mt-gazette-20261204t052523z) | gazette | 3 | 0 | 0 | 0 | 37 (0) | l-ebda bidla | — |
| [2026-12-04 05:06](checks/2026-12.md#mt-legislation-mt-20261204t050645z) | legislation-mt | 724 | 0 | 0 | 0 | 39 (0) | l-ebda bidla | — |
| [2026-12-03 05:25](checks/2026-12.md#mt-gazette-20261203t052545z) | gazette | 10 | 7 | 0 | 0 | 37 (0) | instabu bidliet | — |
| [2026-12-03 05:06](checks/2026-12.md#mt-legislation-mt-20261203t050645z) | legislation-mt | 724 | 0 | 0 | 0 | 39 (0) | l-ebda bidla | — |
| [2026-12-02 05:26](checks/2026-12.md#mt-gazette-20261202t052612z) | gazette | 9 | 0 | 0 | 0 | 37 (0) | l-ebda bidla | — |
| [2026-12-02 05:07](checks/2026-12.md#mt-legislation-mt-20261202t050714z) | legislation-mt | 724 | 0 | 0 | 0 | 39 (0) | l-ebda bidla | — |
| [2026-12-01 05:26](checks/2026-12.md#mt-gazette-20261201t052609z) | gazette | 3 | 0 | 0 | 0 | 30 (0) | l-ebda bidla | — |
| [2026-12-01 05:07](checks/2026-12.md#mt-legislation-mt-20261201t050714z) | legislation-mt | 724 | 0 | 0 | 0 | 39 (0) | l-ebda bidla | — |
| [2026-11-30 05:25](checks/2026-11.md#mt-gazette-20261130t052526z) | gazette | 3 | 0 | 0 | 0 | 30 (0) | l-ebda bidla | — |
| [2026-11-30 05:06](checks/2026-11.md#mt-legislation-mt-20261130t050626z) | legislation-mt | 726 | 0 | 0 | 0 | 39 (0) | instabu bidliet | [2](https://github.com/lexifina/malta-law/compare/8417aa29a51f...f6fdad135827) |
| [2026-11-29 05:27](checks/2026-11.md#mt-gazette-20261129t052700z) | gazette | 18 | 12 | 3 | 0 | 30 (0) | instabu bidliet | — |
| [2026-11-29 05:07](checks/2026-11.md#mt-legislation-mt-20261129t050756z) | legislation-mt | 731 | 3 | 1 | 0 | 39 (0) | instabu bidliet `verify-differ` | [4](https://github.com/lexifina/malta-law/compare/aa1cbc6c7903...6edb076f3dd4) |
| [2026-11-28 05:25](checks/2026-11.md#mt-gazette-20261128t052511z) | gazette | 15 | 0 | 0 | 0 | 31 (0) | l-ebda bidla | — |
| [2026-11-28 05:05](checks/2026-11.md#mt-legislation-mt-20261128t050522z) | legislation-mt | 728 | 0 | 4 | 0 | 39 (0) | instabu bidliet | — |
| [2026-11-27 05:24](checks/2026-11.md#mt-gazette-20261127t052425z) | gazette | 6 | 0 | 2 | 0 | 21 (0) | instabu bidliet | — |
| [2026-11-27 05:04](checks/2026-11.md#mt-legislation-mt-20261127t050436z) | legislation-mt | 736 | 0 | 2 | 0 | 39 (0) | instabu bidliet `audit-disagrees` | [3](https://github.com/lexifina/malta-law/compare/66cdde84d4d3...4e697d58c954) |
| [2026-11-26 05:30](checks/2026-11.md#mt-gazette-20261126t053054z) | gazette | 9 | 0 | 3 | 0 | 23 (0) | instabu bidliet `audit-disagrees` | — |
| [2026-11-26 05:10](checks/2026-11.md#mt-legislation-mt-20261126t051013z) | legislation-mt | 743 | 0 | 4 | 0 | 39 (0) | instabu bidliet `audit-disagrees` | [4](https://github.com/lexifina/malta-law/compare/e13476ca3660...8af0d6bd6cc1) |
| [2026-11-25 05:27](checks/2026-11.md#mt-gazette-20261125t052755z) | gazette | 5 | 0 | 0 | 0 | 26 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-11-25 05:08](checks/2026-11.md#mt-legislation-mt-20261125t050821z) | legislation-mt | 729 | 0 | 0 | 0 | 39 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-11-24 00:25](checks/2026-11.md#mt-gazette-20261124t002526z) | gazette | 6 | 0 | 0 | 0 | 26 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-11-24 00:04](checks/2026-11.md#mt-legislation-mt-20261124t000443z) | legislation-mt | 739 | 0 | 0 | 0 | 41 (0) | instabu bidliet `audit-disagrees` | [3](https://github.com/lexifina/malta-law/compare/08a837235d8b...f910a6a07ddd) |
| [2026-11-24 00:04](checks/2026-11.md#mt-gazette-20261124t000420z) | gazette | 2 | 0 | 0 | 0 | 26 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-11-23 21:43](checks/2026-11.md#mt-legislation-mt-20261123t214330z) | legislation-mt | 5068 | 0 | 0 | 0 | 39 (0) | l-ebda bidla `verify-differ` `audit-disagrees` | — |
| [2026-11-23 21:42](checks/2026-11.md#mt-gazette-20261123t214212z) | gazette | 6 | 0 | 0 | 0 | 26 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-11-23 21:35](checks/2026-11.md#mt-legislation-mt-20261123t213542z) | legislation-mt | 233 | 0 | 0 | 0 | 39 (0) | il-verifika falliet | — |
| [2026-11-23 21:32](checks/2026-11.md#mt-gazette-20261123t213228z) | gazette | 9 | 0 | 0 | 0 | 26 (0) | l-ebda bidla `audit-disagrees` | — |
| [2026-11-23 21:21](checks/2026-11.md#mt-legislation-mt-20261123t212128z) | legislation-mt | 393 | 0 | 0 | 0 | 39 (0) | l-ebda bidla | [41](https://github.com/lexifina/malta-law/compare/5b4cb29d6cc1...ecedd7b51065) |
| [2026-11-23 09:52](checks/2026-11.md#mt-gazette-20261123t095225z) | gazette | 84 | 0 | 0 | 0 | 70 (0) | l-ebda bidla `publish-lag` | — |

## Ivverifika int stess

```
python tools/checktrail.py                      # l-aħħar verifika ta’ kull sors
python tools/checktrail.py --day 2026-11-23     # kull verifika ta’ jum
python tools/checktrail.py --act <id>           # meta liġi dehret u ġiet ippubblikata
git log --grep='^Kind: check' --format='%ci %s'  # il-verifiki fl-istorja
```

Il-pubblikazzjoni uffiċjali biss għandha saħħa legali; it-testi hawn huma kopji biex jinqraw u jitfittxu.
