# Systematic literature review: search and screening (PRISMA 2020)

- **Database:** OpenAlex (api.openalex.org), title + abstract search
- **Search date:** 13.12.2026
- **Years:** 2015–2026
- **Query:**
  ("social engineering" OR phishing OR scam OR smishing) AND (detection OR detecting OR classification)
  AND ("machine learning" OR "deep learning" OR transformer OR BERT OR "large language model")

| Stage | n |
|---|---|
| Records identified | 9,111 |
| Removed before screening (not article/preprint, non-English, retracted) | 4,227 |
| Titles screened | 4,884 |
| Excluded by title | 4,173 |
| Abstracts assessed | 711 |
| Excluded (23 reviews/surveys, 104 without reported metrics) | 127 |
| Eligible, full-text review in progress | 584 |
| Included so far from database | 12 |
| Included via citation search | 6 |
| **Included so far** | **18** |

## Screening criteria
- **Title:** mentions phishing / scam / fraud / social engineering / smishing / spam **and** a text channel
  or NLP method (e-mail, SMS, message, chat, social media, Telegram, WhatsApp, NLP, BERT, LLM, transformer);
  excluded: URL / website / image / voice / video / blockchain / transactions / malware / fake reviews / fake news.
- **Abstract:** excluded reviews and surveys and studies that report no metrics (accuracy, precision, recall, F1, AUC).
  Records without an abstract in OpenAlex are kept for full-text check.

Every record with its decision: `prisma_screening.csv`.
