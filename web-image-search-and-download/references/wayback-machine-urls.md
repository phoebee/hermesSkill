# Wayback Machine URLs

## Base URL

`https://web.archive.org/web/`

## Search syntax

To find captures of a specific URL:
```
https://web.archive.org/web/20230000000000/https://aliceinborderland.com/
```

The `20230000000000` is a wildcard for any timestamp in 2023.

## Direct timestamp capture

To go directly to a specific capture:
```
https://web.archive.org/web/20230817061052/http://aliceinborderland.com/
```

## Searching by content

Use the search bar on Wayback Machine:
```
site:aliceinborderland.com "Dr. Amamiya"
```

Or search by character name alone:
```
site:aliceinborderland.com "Amamiya"
```

## Common patterns

- Official sites often redirect to "for sale" pages (Afternic/GoDaddy)
- Character-specific pages may not exist on official sites
- Fan sites and wikis are more likely to have character pages

## When Wayback fails

- 404 — no capture exists for that URL
- 302 redirect — the site was redirecting at capture time
- Empty page — the capture exists but content wasn't saved properly