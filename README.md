# Speech reduction claims in 30 office phone booth documents

A buyer sees 35 dB, NIC 25 and 22.7 dB in the same [product sheet](https://spacestor.com/media/products/portals_quiet_technical_data_sheet_us.pdf#page=3). Which figure describes speech through the assembled booth? In this example, **22.7 dB**. The other numbers refer to materials and a different rating.

[Read the Prooffie audit](https://prooffie.com/research/pod-acoustics) · [Original CSV](https://prooffie.com/research-data/pod-acoustics-2026-12-18.csv) · [Normalized data](data/disclosures.csv) · [Method and columns](METHODOLOGY.md)

## What appears in the same document?

| ISO 23351-1 named | Numeric result shown | No numeric result | Total |
| --- | ---: | ---: | ---: |
| Yes | 9 | 8 | 17 |
| No | 2 | 11 | 13 |
| Total | 11 | 19 | 30 |

A search for the test name alone would return 17 documents. Eight of those leave the reader looking elsewhere for a figure. The nine with both pieces of information cover six brands.

## Check a quote

Open **index.html** from the downloaded release. Search by model, select the records you need, then print a list of questions for suppliers. Ask for the report on the exact size, glazing, seal and ventilation configuration quoted. For an on-site check, use [fictional calls and a listening sheet](https://prooffie.com/research/salary-privacy).

Run `python check.py` from this directory with Python 3.10 or later to reconstruct the table and check the CSV. No additional packages are needed.

## Scope and interests

Each observation describes one selected document on 18 December 2026. A different revision or a separate laboratory report can contain additional evidence. This purposive sample cannot establish a market share, a product ranking or how many words a listener can understand.

Prooffie markets office pods. Its Solo appears in the group with neither item. Prooffie reports using AI to help collect and check sources, run calculations and prepare the research. The transformation here checks consistency against the published audit. It does not independently retest the products.

## Citation

Prooffie Research (2026). *Speech reduction claims in 30 office phone booth documents*. Version 1.0.0. [Research and corrections](https://prooffie.com/research/pod-acoustics). Please include the observation date when quoting a row. Send [corrections](https://prooffie.com/contact) with the model, document revision and page number.
