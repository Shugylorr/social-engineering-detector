# Systematic literature review: search and screening (PRISMA 2020)

- **Database:** OpenAlex (api.openalex.org), title + abstract search; two queries (English; Russian / Kazakh)
- **Search date:** 13.12.2026
- **Years:** 2015–2026
- **Query:**
  ("social engineering" OR phishing OR scam OR smishing) AND (detection OR detecting OR classification)
  AND ("machine learning" OR "deep learning" OR transformer OR BERT OR "large language model")

## Query 1: English

| Stage | n |
|---|---|
| Records identified | 9,111 |
| Removed before screening (types other than article and preprint; non-English; retracted) | 4,227 |
| Titles screened | 4,884 |
| Excluded by title | 4,173 |
| Abstracts assessed | 711 |
| Excluded (23 reviews/surveys, 104 without reported metrics) | 127 |
| Eligible, full-text review in progress | 584 |
| Included so far from database | 12 |

## Query 2: Russian / Kazakh (searched 15.12.2026)

OpenAlex has no Russian stemming, so every target word form was searched separately
(фишинг, фишинга, фишинговых, …, "социальной инженерии", мошенничества, мошеннических, …, алаяқтық, фишингтік,
phishing, "social engineering", fraud, scam, smishing) with `language:ru|kk`, 2015–2026,
and the union was filtered by method terms (машинное обучение, нейронные сети, языковые модели, трансформер, BERT,
machine learning, deep learning, …).

| Stage | n |
|---|---|
| Records identified | 187 |
| Removed before screening (other types: 14 theses, 9 conference-paper, 4 peer-review reports, 1 dataset, 1 other) | 29 |
| Titles screened | 158 |
| Excluded by title | 146 |
| Abstracts assessed | 12 |
| Excluded (2 reviews, 7 no metrics / no detection) | 9 |
| **Included** | **3** |

Decisions: `prisma_screening_ru_kz.csv`.

## Total

| Source | Included |
|---|---|
| Query 1 (English) | 12 |
| Query 2 (Russian / Kazakh) | 3 |
| Citation search (Lansley et al., SEADer++) | 1 |
| **Included studies** | **16** |

Methodological sources (BERT, XLM-R, ReAct, RAG, prompt injection) are cited outside PRISMA.

## Eligibility notes
- Included types: OpenAlex `article` and `preprint` in both queries. Preprints (arXiv, Zenodo) are **allowed**: LLM-based detection work appears first as preprints; they are marked as preprints in the references.
- Title screening used keyword rules (`screen.py` logic); every included record was checked manually.
- Planned before 10.01.2027: IEEE Xplore and CyberLeninka / eLibrary searches.

## Screening criteria
- **Title:** mentions phishing / scam / fraud / social engineering / smishing / spam **and** a text channel
  or NLP method (e-mail, SMS, message, chat, social media, Telegram, WhatsApp, NLP, BERT, LLM, transformer);
  excluded: URL / website / image / voice / video / blockchain / transactions / malware / fake reviews / fake news.
- **Abstract:** excluded reviews and surveys and studies that report no metrics (accuracy, precision, recall, F1, AUC).
  Records without an abstract in OpenAlex are kept for full-text check.

Every record with its decision: `prisma_screening.csv` (English) and `prisma_screening_ru_kz.csv` (Russian / Kazakh).
