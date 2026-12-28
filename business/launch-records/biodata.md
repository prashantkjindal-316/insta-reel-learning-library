# Launch record: biodata maker

Test version, 27 December 2026. File: `business/tools/biodata.html`. It is a simple page with no login and no payment.

**In one line.** When a family starts looking for a match, someone has to make a neat biodata on a phone and send it on WhatsApp the same day.

**Version one does this.** Fill a form, pick one of six looks and one of four heading languages, add a photo, save a picture or a PDF, or copy it as a WhatsApp message. Done means a stranger does that on their own phone without help.

**Not in version one.** Ten languages, kundli, matching, logins, saved profiles, a link instead of a file, paid designs.

**Rebuilt on 28 December.** New: a 3D card that opens and fills in as you type, twelve designs, optional rashi and gotra lines, a first look copy with no phone or address, and the name of the family it was sent to at the bottom. The gates have not moved. No stranger has used it.

| Gate | State | Evidence |
|---|---|---|
| 1. Problem | Open | No conversations yet. Needs five. Questions are in `talks/README.md` |
| 2. Business | Open | Two rivals charge, amount not found. Nobody has been asked to pay us |
| 3. Scope | Done, except the name check | This page. The name is now just Biodata, which nobody can own. It needs a real name before a launch. Trademarks, web addresses and stores not checked |
| 4. Build | Works in our tests, not with strangers | `tests/biodata.test.js`: long text, four languages, bad photo, both files, phone and laptop widths, light and dark |
| 5. Ready | Part done | Privacy note is on the page. axe found no faults in light or dark. The Tab key reaches everything. On a slowed down laptop the main part shows in under a second and the page stays still. No outside requests. That is our own machine, not a real phone |
| 6. Launch | Not started | |
| 7. Learn | Not started | |

**Still to do for Gate 5.** Ask someone who reads Marathi and someone who reads Gujarati to check the headings. Claude wrote them. Try it on a real cheap Android and an iPhone. Check the name.

**Done on 27 December.** The page has a privacy note. The letters now come from our own folder and not from Google, so nothing about the visitor goes to anyone else. The page is also blocked from sending anything out, and `tests/privacy.test.js` checks that. It used to jump while loading and pull 609 KB. Now it stays still and pulls about 500 KB, because the new cover picture came later.

**Also on 27 December.** New look, three more designs, a WhatsApp message, and a button on the phone that jumps to your page. `SCORECARD.md` has the marks.

**Main risk.** A biodata has a phone number, a birth date and sometimes caste and income. The page keeps none of it. Never add a server that does without all of Gate 5.

## Launch record

| Decision | Answer |
|---|---|
| Promise | A neat marriage biodata from your phone, free, that you can still change tomorrow |
| First customers | The son, daughter or cousin who makes the biodata for the family |
| Who uses, decides and pays | The young person uses it, the parents decide when it is ready, nobody pays today |
| Not for | Families who want matching, kundli or a designer |
| What they use now | A Word file, a cousin, a cyber cafe or an app. This is our guess until the five talks |
| Rivals | biodatamaker.app and marriagebiodatamaker.app. See `ideas/evidence.md` |
| What is different | You see all of it before you save, and changing it later is free. Those are the top complaints about one paid rival |
| Countries and languages | India. Headings in four languages |
| Website, app or both | Website |
| Price | Free |
| Monthly fixed cost | ₹0 on free hosting, if it has no web address of its own |
| Main number | Biodatas saved. We can't count it yet, because the page sends nothing out |
| Target | Three of five people finish one on their own phone, by 3 January 2027 |
| Support and roll back | Prashant, unless he names someone |
| Launch dates | Not set. Gate 1 comes first |

**Money.** Close to zero cost for each person. Break even is not worked out, because there is no price yet.

**Kill rule.** By 10 January 2027, if three of five people did not have this problem lately, park it.
