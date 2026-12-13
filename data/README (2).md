# Data

## Sources
- SMS Spam Collection (UCI, Almeida et al., 2011): open baseline data, English.
- Nazario Phishing Corpus: phishing e-mails, English.
- RU/KZ scam messages: collected from public police/bank warnings and public posts; anonymized (names, phone and card numbers removed).
- Synthetic messages generated with an LLM.

## Split rules
- The split is done **by source**, not by random message: messages from one source (channel, account, article) never appear in both train and test.
- Synthetic messages are used **only in the training set**. Validation and test sets contain only real messages.
- Stratified 70 / 15 / 15 by class (safe / suspicious / scam).

Large files are not stored in the repository: see download links above.
