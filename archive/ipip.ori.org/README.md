<!-- SPDX-License-Identifier: MIT. Copyright (c) Quarterdeck. -->

# Archive copy of the IPIP website

This folder is a copy of the website of the International Personality Item Pool (IPIP),
https://ipip.ori.org/, taken on 24 November 2026. The items in the two Open Leadership profiles
come from the IPIP. Lewis R. Goldberg, who started the IPIP and wrote the site, died on 29 March
2026. We keep this copy so that the pool, its scale keys and its guidance stay available if the
site goes offline.

Start at [the home page of the copy](index.htm).

## What is in the copy

- Each page and file that a link on the site reaches, and `newTranslations.htm`, which no link
  reaches. The files have no change: each file is byte for byte as the server sent it.
- [MANIFEST.csv](MANIFEST.csv) lists each file with its address, size, SHA-256 checksum and the
  date it was taken. At the end it lists the links that failed (34 on 24 November 2026). They
  were already broken on the live site: most are helper files of pages exported from Word.
- Links to other websites go to those websites. They are not copied.

One link on the site differs from its file name only in upper and lower case
(`newSingleconstructs.htm` for `newSingleConstructs.htm`). The original server ignores case, but
this copy does not, so that one link does not open here.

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

Use the guidance in the copy of [the citation page](newCitation.htm), and cite the original
address, https://ipip.ori.org/. Do not cite this copy as the source.

## Other copies

The Internet Archive also keeps copies of the site:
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

From the root of the repository:

```
python3 tools/mirror_ipip.py archive/ipip.ori.org
```

The script uses only the Python standard library. It sends one request each second. It does not
delete files that are no longer on the site, so to make a clean copy, delete the folder (but keep
this README) and run the script again.
