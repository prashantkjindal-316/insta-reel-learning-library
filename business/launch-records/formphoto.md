# Launch record: form photo and signature

Test version, 27 December 2026. File: `business/tools/formphoto.html`. It is a simple page with no login and no payment.

**In one line.** When someone fills an exam or job form near the last date, the site rejects the photo or signature for its size, and they need it right in a minute.

**Version one does this.** Pick a picture, type the size and KB from the notice, move it, save a JPG that fits. It can whiten the paper behind a signature and print a name and date under a photo. Done means the saved file is accepted by a real form.

**Not in version one.** Ready made settings for each exam, PDF tools, background removal, changing a face.

| Gate | State | Evidence |
|---|---|---|
| 1. Problem | Open | No conversations yet. Large rivals show people search for it, but that is not five conversations |
| 2. Business | Open | Ads only, not tested |
| 3. Scope | Done, except the name check | This page |
| 4. Build | Works in our tests, not with strangers | `tests/formphoto.test.js`: seven size rules, centimetres, impossible rules, a grey signature photo, phone and laptop widths |
| 5. Ready | Open | See below |
| 6. Launch | Not started | |
| 7. Learn | Not started | |

**Still to do for Gate 5.** Upload one saved photo and one signature to a real form and see them accepted. This is the test that matters and we could not do it. Try a real cheap Android and an iPhone. Write a short privacy note that mentions Google Fonts.

**Main risk.** Exam rules change and some exams now want a live photo. So the page has no exam presets. It tells people to copy the rule from their own notice.

**Money.** Close to zero cost for each person. ₹10,000 a month from ads needs about 24,000 to 61,000 views at one agency's rates.

**Kill rule.** By 10 January 2027, if three of five people did not have a file rejected lately, park it.
