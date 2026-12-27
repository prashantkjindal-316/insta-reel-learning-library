# Launch record: biodata maker

Test version, 27 December 2026. File: `business/tools/biodata.html`. It is a simple page with no login and no payment.

**In one line.** When a family starts looking for a match, someone has to make a neat biodata on a phone and send it on WhatsApp the same day.

**Version one does this.** Fill a form, pick one of three looks and one of four heading languages, add a photo, save a picture or a PDF. Done means a stranger does that on their own phone without help.

**Not in version one.** Ten languages, kundli, matching, logins, saved profiles, a link instead of a file, paid designs.

| Gate | State | Evidence |
|---|---|---|
| 1. Problem | Open | No conversations yet. Needs five |
| 2. Business | Open | No price found, nobody asked to pay |
| 3. Scope | Done, except the name check | This page |
| 4. Build | Works in our tests, not with strangers | `tests/biodata.test.js`: long text, four languages, bad photo, both files, phone and laptop widths, light and dark |
| 5. Ready | Open | See below |
| 6. Launch | Not started | |
| 7. Learn | Not started | |

**Still to do for Gate 5.** Ask someone who reads Marathi and someone who reads Gujarati to check the headings. Claude wrote them. Try it on a real cheap Android and an iPhone. Write a short privacy note. The page keeps everything on the phone, but it loads its letters from Google Fonts, so say so. Check the name.

**Main risk.** A biodata has a phone number, a birth date and sometimes caste and income. The page keeps none of it. Never add a server that does without all of Gate 5.

**Money.** Close to zero cost for each person. Break even is not worked out, because there is no price yet.

**Kill rule.** By 10 January 2027, if three of five people did not have this problem lately, park it.
