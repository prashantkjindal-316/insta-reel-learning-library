# Launch record: First Chai

**Parked on 28 December 2026.** It works, but the hard part is finding news every morning and the page can't do that. Nothing more gets built unless someone asks to run one.

Test version, 28 December 2026. File: `business/tools/chai.html`. No login, no payment, no server. It is our small take on 6AM City.

**In one line.** Write a one page morning letter about your own city in one sitting, and send it on WhatsApp before people leave for work.

**Version one does this.** You fill one story, or up to nineteen small fields, and the page appears beside them, or below them on a phone. Every piece of news needs the name of who told you, or none of the four buttons will send it. A photo turns into newspaper dots. It goes out as a WhatsApp message, a picture, an email or a link. Tomorrow's page keeps your city and your name. Done means one person sends seven letters in seven mornings and somebody asks for the eighth.

**Not in version one.** Finding the news, a list of readers, sending by itself, payments from shops, counting who opened it.

| Gate | State | Evidence |
|---|---|---|
| 1. Problem | Open | No conversations yet. Needs five people who would read it and two who would write it |
| 2. Business | Open | No shop has been asked to pay |
| 3. Scope | Done, except the name check | Trademarks and web addresses for First Chai not checked |
| 4. Build | Works in our tests, not with strangers | `tests/chai.test.js`: no source means no letter, all four ways out, links that were cut or tampered with, very long names, Hindi labels |
| 5. Ready | Part done | Privacy note is on the page. No outside requests. No real phone has been tried |
| 6. Launch | Not started | |
| 7. Learn | Not started | |

**Say this honestly.** The page can't tell if a source is lying. It only makes the writer put a name down. The money part on the page is a sum with numbers you type, not a promise.

**Main risk.** Writing every morning is hard. Most people will stop by day four. The tool does not fix that, a paying shop might.

## Launch record

| Decision | Answer |
|---|---|
| Promise | One page about your city, with a name behind every line |
| First customers | One person in one city who already runs a busy WhatsApp group |
| Who uses, decides and pays | The writer uses it and decides. A local shop pays |
| Not for | News companies with reporters |
| What they use now | Long forwards, city pages on Instagram, the newspaper. This is our guess until the talks |
| Rivals | [6AM City](https://6amcity.com/about) in the US. [Lokal](https://yourstory.com/2022/03/product-roadmap-lokal-hyperlocal-content-social-media-app) here, mostly in smaller towns. One quick search did not show a daily city letter for Bengaluru, Pune or Mumbai. That is not proof there isn't one |
| What is different | No line goes out without a source. In January 2025 [Nieman Lab wrote about Good Daily](https://www.niemanlab.org/2025/01/inside-a-network-of-ai-generated-newsletters-targeting-small-town-america/), more than 350 machine written city letters in the US run by one person, with testimonials it called made up. The founder said they were blended from real ones. [6AM City later bought it](https://www.niemanlab.org/reading/6am-citys-secret-weapon-400-newsletters-with-no-staff/). So a cheap machine version of this idea already exists there, and trust is the part left to win |
| Countries and languages | India. English, with Hindi as a switch |
| Website, app or both | Website |
| Price | Free page. The thing to sell is the one shop line at the bottom |
| Monthly fixed cost | ₹0 on free hosting |
| Main number | Letters sent in the first seven days |
| Target | One writer sends seven letters in seven mornings by 15 January 2027 |
| Support and roll back | Prashant, unless he names someone |
| Launch dates | Not set. Gate 1 comes first |

**Kill rule.** If three people try and nobody gets to day seven, park it.
