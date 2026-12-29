# Data dictionary and coding rules

The [18 December audit](https://prooffie.com/research/pod-acoustics) revisited the 30 documents selected on 17 December. Each observation pairs one model with one selected product page or brochure. Several models share a brand. The documents are a convenience sample and are subject to revision. This release does not archive manufacturer files.

The transformation retains the original decisions and short review notes. The two disclosure flags are independent. A reference to ISO 23351 without the part number does not count as the exact method. A performance class, panel value, STC or NIC alone does not count as a speech reduction figure for the enclosure. A separate test report never fills a gap in the selected document.

For example, the selected Abstracta page reports 31.2 dB but omits the part number beside the figure. A separate report appears in the secondary evidence fields. The row stays in the figure only group.

| Column | Interpretation |
| --- | --- |
| reviewed | Date of the review in YYYY-MM-DD format |
| brand, model | Product labels in the audit |
| iso_named | 1 if the document names ISO 23351-1, otherwise 0 |
| speech_db | Reported speech level reduction in decibels. Empty means absent. Never substitute zero. |
| disclosure | Both, Method only, Number only, or Neither. Derived from the preceding two fields. |
| scope | Context of the claim, as described by the reviewers |
| note | Original coding note, written from Prooffie's perspective |
| document_url | Selected document, including a page reference where available |
| secondary_evidence, secondary_url | Optional supporting reference and link, excluded from scoring |

Reproduce the totals with `python check.py`. To compare each row against a downloaded [source CSV](https://prooffie.com/research-data/pod-acoustics-2026-12-18.csv), pass its path as the first argument. The second check expects the original 12 column order. The data describe documentation available at the time. The products have not been tested by the authors for this dataset.
