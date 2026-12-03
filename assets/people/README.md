# Volunteer portraits

Drop one image per person here, named by **first name**, lower case:

```
ajay.jpg
archan.jpg
joe.jpg
partha.jpg
saugata.jpg
```

The contributors page already points at these paths. Until a file exists the page shows
the person's initials in a coloured disc — nothing breaks, and adding the file is the
only step needed to publish the portrait.

## Requirements

- **Square**, 400×400 or larger. The page crops to a circle with `object-fit: cover`,
  so keep the face centred.
- **Consistent framing across all five** — same head-and-shoulders crop, similar
  background treatment. Mismatched crops make a grid look ranked.
- **File size under 150 KB** where possible; JPEG at quality 85 is fine.
- **Rights**: the photograph must be one the person owns or has permission to publish.
  Do not copy images from LinkedIn or other platforms — they are not ours to serve, and
  their CDN URLs expire.
- **Alt text**: the page currently marks portraits as decorative (`alt=""`) because the
  name is adjacent. If a portrait is ever used without the name beside it, add the name.

## Adding a person

Add the card to `contributors.html` **in alphabetical order**, in the same form as the
others: avatar, name, one line describing what they bring to BharatShield, LinkedIn link.
No titles, no ordering by seniority.
