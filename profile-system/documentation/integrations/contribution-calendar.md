# Calendar aggregation

A single GraphQL contribution-calendar response supplies the trailing 365 UTC dates for the public contribution total and distinct days with positive counts. The equalizer groups the latest 364 dates into 52 seven-day bins; the oldest date of the 365-day window is excluded from this equalizer. The latest date can be partial when collected before midnight UTC. Duplicate days, incomplete coverage, mismatched totals or restricted contributions preserve the last valid snapshot. A missing detailed snapshot yields a neutral equalizer.
