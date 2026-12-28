# Launch record: form signature and photo

Test version, 27 December 2026. File: `business/tools/formphoto.html`. It is a simple page with no login and no payment.

**In one line.** When someone fills an exam or job form near the last date, the site rejects the photo or signature for its size, and they need it right in a minute.

**Version one does this.** Pick a picture, type the size and KB from the notice, move it, save a JPG that fits. It finds the signature on a photo of the whole page, cuts to it, whitens the paper behind it and print a name and date under a photo. Done means the saved file is accepted by a real form.

**Not in version one.** Ready made settings for each exam, PDF tools, background removal, changing a face.

**Rebuilt on 28 December.** New: a 3D desk where the stamp falls only when the file fits, ready sizes for IBPS, UPSC, SSC and railway forms, a thumb print, a declaration, a photo and signature joiner, drawing your signature, and a check list. This changes the older line below that says there are no exam sizes. Exam rules still change, so check your own notice. The gates have not moved. No stranger has used it.

| Gate | State | Evidence |
|---|---|---|
| 1. Problem | Open | No conversations yet. Questions are in `talks/README.md`. Large rivals show people search for it, but that is not five conversations |
| 2. Business | Open | Ads only, not tested |
| 3. Scope | Done | This page. The name just says what it does, so there is no brand to check |
| 4. Build | Works in our tests, not with strangers | `tests/formphoto.test.js`: seven size rules, the 2026 signature sizes for SSC, railway NTPC and UPSC, centimetres, impossible rules, a grey signature photo, phone and laptop widths |
| 5. Ready | Part done | Privacy note is on the page. axe found no faults in light or dark. The Tab key reaches everything. On a slowed down laptop the main part shows in under a second and the page stays still. No outside requests. That is our own machine, not a real phone |
| 6. Launch | Not started | |
| 7. Learn | Not started | |

**Still to do for Gate 5.** Upload one saved photo and one signature to a real form and see them accepted. This is the test that matters and we could not do it. Try a real cheap Android and an iPhone.

**Done on 27 December.** The page has a privacy note, the letters come from our own folder, and the page is blocked from sending anything out.

**What changed.** SSC CGL 2026 and the two railway NTPC notices now take the photo live on camera. Only the signature is uploaded. This comes from coaching sites, we did not open the notices. So the page now opens on the signature. We did not add anything new, we only changed which one comes first. Details are in `ideas/evidence.md`.

**Main risk.** Exam rules change, and if the signature goes live too, this tool is finished. So the page has no exam presets. It tells people to copy the rule from their own notice.

## Launch record

| Decision | Answer |
|---|---|
| Promise | Your signature or photo at the exact size the form wants, in a minute |
| First customers | People filling SSC, railway, bank or state exam forms on their phone |
| Who uses, decides and pays | One person does all of it, and expects it free |
| Not for | Anyone who wants their face or background changed |
| What they use now | pi7.org, a cyber cafe, or trying again and again. The last two are our guess until the five talks |
| What is different | The picture never leaves the phone |
| Why now | Live photos took away half the job, so the signature is what still gets rejected. That is our reading, ask people |
| Countries and languages | India. English for now |
| Website, app or both | Website |
| Price | Free |
| Monthly fixed cost | ₹0 on free hosting, if it has no web address of its own |
| Main number | Files saved. We can't count it yet, because the page sends nothing out |
| Target | One saved signature accepted by a real form, by 3 January 2027 |
| Support and roll back | Prashant, unless he names someone |
| Launch dates | Not set. Gate 1 comes first |

**Money.** Close to zero cost for each person. ₹10,000 a month from ads needs about 24,000 to 61,000 views at one agency's rates.

**Kill rule.** By 10 January 2027, if three of five people did not have a file rejected lately, park it.
