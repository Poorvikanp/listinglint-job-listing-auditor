# ListingLint audit

- Data type: **SYNTHETIC**
- Listings checked: 8
- Rows verified by a person: 0 of 8
- Checked as of: 2026-12-29
- Items for review: 6

A finding is a prompt for human review. It does not mean that a listing is wrong or fraudulent.

| rule | category | listing_ids | details | evidence | human_decision | reviewer_note |
|---|---|---|---|---|---|---|
| R1 missing field | missing_data | S1 | Empty: hours_per_week |  |  |  |
| R2 deadline | invalid_value | S2 | Not a YYYY-MM-DD date: 31/01/2027 |  |  |  |
| R2 deadline | possible_inconsistency | S3 | Deadline 2026-11-30 is before 2026-12-29 |  |  |  |
| R3 duplicate | possible_inconsistency | S4 S5 | Same title: research intern |  |  |  |
| R3 duplicate | possible_inconsistency | S4 S5 | Same url: https://example.com/same |  |  |  |
| R4 similar title, different pay | possible_inconsistency | S6 S7 | 'Web Design Intern' (INR 5000/month) vs 'Web Design and Branding Intern' (Unpaid) |  |  |  |
