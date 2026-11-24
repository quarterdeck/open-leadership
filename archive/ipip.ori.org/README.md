<!-- SPDX-License-Identifier: MIT. Copyright (c) Quarterdeck. -->

# Archive copy of the IPIP website

This folder is a copy of the website of the International Personality Item Pool (IPIP),
https://ipip.ori.org/, taken on 24 November 2026. The items in the two Open Leadership profiles
come from the IPIP. Lewis R. Goldberg, who started the IPIP and wrote the site, died on 29 March
2026. We keep this copy so that the pool, its scale keys and its guidance stay available if the
site goes offline.

Start at [the home page of the copy](home.md).

## What is in the copy

- Each page that a link on the site reaches, and `newTranslations.htm`, which no link reaches,
  made into a Markdown file. The text, the tables and the links are kept. The layout, colours
  and fonts of the site are not.
- The documents on the site (PDF, Word, Excel, CSV and one image), with no change.
- [MANIFEST.csv](MANIFEST.csv) lists each address with the file it became, and the size and
  SHA-256 checksum of the file as the server sent it. At the end it lists the links that failed
  (34 on 24 November 2026). They were already broken on the live site: most are helper files
  of pages exported from Word.

How the pages were changed:

- `index.htm` is now `home.md`, and each other page `name.htm` is now `name.md`.
- Spaces in file names are now hyphens.
- Links between pages go to the Markdown files. A link to a page that the site does not have
  goes to its original address. Links to places in a page (`#name`) go to the top of the page.
- Each page starts with a line that gives its original address.
- Tables that the site used only for layout are now plain text. Each cell of a data table is on
  one line.
- The helper files that Word saves with an HTML page (`*_files` folders) are not kept.

## Licence and ownership

This folder is not under the MIT licence of the rest of the repository, and Quarterdeck does not
own it. Only this README and `MANIFEST.csv` were written for Open Leadership.

The site says:

> The items and scales are in the public domain, which means that one can copy, edit, translate,
> or use them for any purpose without asking permission and without paying a fee.

> Because the IPIP has been placed in the public domain, permission has already been
> automatically granted for any person to use IPIP items, scales, and inventories for any
> purpose, commercial or non-commercial.

The site gives no licence for its other content (the guides, the history, the publication list,
the technical report and the translations). That content stays with the Oregon Research
Institute and the authors.

## How to cite the IPIP

Use the guidance in the copy of [the citation page](newCitation.md), and cite the original
address, https://ipip.ori.org/. Do not cite this copy as the source.

## Other copies

The Internet Archive keeps copies of the original pages, with their layout:
https://web.archive.org/web/*/ipip.ori.org/*

On 24 November 2026 we asked the Internet Archive to save these main pages again:

- [index.htm](https://web.archive.org/web/20261124165740/https://ipip.ori.org/index.htm)
- [newPermission.htm](https://web.archive.org/web/20261124165819/https://ipip.ori.org/newPermission.htm)
- [newCitation.htm](https://web.archive.org/web/20261124165901/https://ipip.ori.org/newCitation.htm)
- [AlphabeticalItemList.htm](https://web.archive.org/web/20261124165936/https://ipip.ori.org/AlphabeticalItemList.htm)
- [ItemAssignmentTable.htm](https://web.archive.org/web/20261124170146/https://ipip.ori.org/ItemAssignmentTable.htm)
- [newNEOFacetsKey.htm](https://web.archive.org/web/20261124170318/https://ipip.ori.org/newNEOFacetsKey.htm)
- [new16PFKey.htm](https://web.archive.org/web/20261124170357/https://ipip.ori.org/new16PFKey.htm)
- [newScoringInstructions.htm](https://web.archive.org/web/20261124170436/https://ipip.ori.org/newScoringInstructions.htm)
- [newNorms.htm](https://web.archive.org/web/20261124170515/https://ipip.ori.org/newNorms.htm)
- [newPublications.htm](https://web.archive.org/web/20261124170605/https://ipip.ori.org/newPublications.htm)
- [HistoryOfTheIPIP.htm](https://web.archive.org/web/20261124170644/https://ipip.ori.org/HistoryOfTheIPIP.htm)
- [newTranslations.htm](https://web.archive.org/web/20261124170736/https://ipip.ori.org/newTranslations.htm)
- [newItemTranslations.htm](https://web.archive.org/web/20261124170817/https://ipip.ori.org/newItemTranslations.htm)
- [newMultipleconstructs.htm](https://web.archive.org/web/20261124170942/https://ipip.ori.org/newMultipleconstructs.htm)
- [newSingleConstructs.htm](https://web.archive.org/web/20261124171019/https://ipip.ori.org/newSingleConstructs.htm)
- [newIndexofScaleLabels.htm](https://web.archive.org/web/20261124171145/https://ipip.ori.org/newIndexofScaleLabels.htm)
- [ReliabilityValidity.htm](https://web.archive.org/web/20261124171224/https://ipip.ori.org/ReliabilityValidity.htm)
- [ESCS_TechnicalReport_January2016.pdf](https://web.archive.org/web/20261124171301/https://ipip.ori.org/ESCS_TechnicalReport_January2016.pdf)

## How to make the copy again

The script needs [pandoc](https://pandoc.org/) (`brew install pandoc`). From the root of the
repository:

```
python3 tools/mirror_ipip.py archive/ipip.ori.org
```

The script downloads the site (one request each second, about 10 minutes) into a temporary folder,
deletes the files in this folder except this README, and writes the new copy. To keep the
download, give a folder as a second argument. If that folder already holds a download, the
script uses it and does not contact the site.
