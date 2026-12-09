# X/Twitter links: use fxtwitter API for fetching

Trigger: fetching content/metadata from x.com or twitter.com links.
Action: fetch via `https://api.fxtwitter.com/<user>/status/<id>` (returns clean JSON), not nitter or scraping x.com directly.
Why: x.com blocks unauthenticated scrapes; fxtwitter is the reliable fetch path that worked all week.
