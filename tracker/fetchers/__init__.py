"""Live-data fetchers. Every module exposes a `fetch()` returning a dict with
keys: value (str), fetched_at (iso8601 str), source (url), live (bool),
       extra (optional dict of structured numeric fields used by traffic-light)."""
