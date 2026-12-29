# Limitations

- **False positives:** different pay can be correct, for example paid and unpaid tracks or different duties. All six public findings are prompts for review, not confirmed errors.
- **False negatives:** similar roles worded differently, or with one-word titles after filtering, are not compared.
- **Threshold:** the 80% title-overlap value was chosen with this public data already seen. It has not been validated on independent data, and precision and recall are not measured.
- **Text comparison:** pay is compared as text, so two wordings of the same amount would be flagged.
- **Manual data:** the public CSV was transcribed with AI assistance from a fetched copy of the page, with pay wording shortened and INR written for the rupee sign. Transcription errors are possible.
- **Unverified:** 0 of 31 public rows are marked as verified by a person.
- **Snapshot:** listings can change after 29 Dec 2026. There is no scraping or automatic refresh.
- **Scope:** only listing-page fields are checked. Role detail pages and selection steps are not.
- **Maturity:** this is a prototype. It has 12 unit tests and no production use or user feedback.
