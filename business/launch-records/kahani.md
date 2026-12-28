# Launch record: And Then What

Test version, 27 December 2026. File: `business/tools/kahani.html`. No login, no payment, no server. It is our take on Storyworth for Indian families, in English first with Hindi and Hinglish as a choice.

**In one line.** Your parents have stories you never asked about. This page gives you forty questions, keeps the answers in their own voice, and turns them into a book.

**Version one does this.** Pick whose trunk it is, open it, pick a thing, and get a question in Hindi, Hinglish or English. Record it in the room, send it on WhatsApp and add the voice note later, or type it. See it as a book, print it, or save the whole thing as one file. A brother and a sister can each collect stories and put them in one book. Done means a stranger gets one true story out of a parent without help.

**Not in version one.** Turning voice into text by itself, a printed book sent home, a person who does the interview, logins, a copy kept online, questions that send themselves.

**Rebuilt on 28 December.** New: a 3D trunk you pull open, one file for the family with the voices inside, five questions from an old photo, words typed while they talk where the browser allows it, and a calendar file with a question every Sunday. The gates have not moved. No stranger has used it.

**The year, added on 28 December.** Prashant asked for Storyworth. We built our own answer to it inside this page, with our own name, look and questions. There is now a tear off wall calendar with one question on each Sunday, or twice a week, or every day. Twelve new questions turn up in their own month, like mangoes in April. The family can send their questions on WhatsApp, you paste them in, and the name of whoever asked goes in the book. There is a card to give as a present, a contents page in the book, and a button to write back and ask one more. That last one matters most. People who review Storyworth say parents [stop after two or three answers](https://memoirji.com/blog/storyworth-reviews/), and that having someone read along keeps them going.

**What Storyworth still does that we don't.** It sends the questions by itself. It takes stories over a normal phone call and types them out. It prints a hardcover and posts it. All three need a server, a phone line or a printer, and all three cost money. Theirs is [$69 to $199](https://welcome.storyworth.com/), read on 28 December 2026. Ours reminds you through your calendar, and you press send.

| Gate | State | Evidence |
|---|---|---|
| 1. Problem | Open | No conversations yet. Needs five people who have a parent or grandparent with stories |
| 2. Business | Open | Rivals charge, so somebody pays. Nobody has been asked to pay us |
| 3. Scope | Done, except the name check | This page. The name, web address and trademark are not checked |
| 4. Build | Works in our tests, not with strangers | `tests/kahani.test.js`, `tests/kahani-family.test.js` and `tests/kahani-year.test.js` |
| 5. Ready | Part done | Privacy note is on the page. No outside requests. No real phone, no iPhone and no real microphone has been tried |
| 6. Launch | Not started | |
| 7. Learn | Not started | |

**What went wrong on the way.** Four checkers looked at the first version. The engineer found ten ways a recorded story could be lost, like a second tap on Record or a full phone. Those are fixed. The product checker found that opening your sister's file replaced your own book. That is fixed and tested. The Hindi was edited line by line. Then Prashant saw the pictures and gave them minus 10 out of 10, and he was right. The toy trunk is gone. The new one is a real rendered scene, played as film.

**Main risk.** The stories live in one browser on one phone. If that is cleared, they go. The page says so, and asks for a saved copy when a story is only on this phone. An iPhone can clear a page that nobody opened for a week. This is the first thing to test on a real one.

**Still to do for Gate 5.** Record a real ten minute story on a cheap Android and on an iPhone. Take a phone call in the middle. Send the saved file on WhatsApp and open it on another phone. Print one book at a shop. Ask someone over sixty to read the Hindi questions.

## Launch record

| Decision | Answer |
|---|---|
| Promise | One true story from your parent this week, in their own voice, kept safe in a book |
| First customers | People in their twenties and thirties who live away from their parents |
| Who uses, decides and pays | The son or daughter does all three. The parent only talks |
| Not for | Families who want someone else to do the interview and write the book |
| What they use now | A voice note that gets lost in WhatsApp, or nothing. This is our guess until the talks |
| Rivals | Ladoo writes the book for you, from [₹92,500, with a ₹990 trial](https://ladoo.ooo/one-story-trial-life-story-books). [Family Fables](https://www.familyfablescompany.com/) does it too. [Storyworth](https://welcome.storyworth.com/blog/storyworth-honest-review) is the American one. Alfaaz and Smriti came up in a search as WhatsApp ones in Indian languages. We have not opened them |
| What is different | Free, in three languages, and nothing leaves the phone. They do the work for you. We don't |
| Countries and languages | India. English, Hinglish and Hindi |
| Website, app or both | Website |
| Price | Free. The thing to try selling is a printed book |
| Monthly fixed cost | ₹0 on free hosting |
| Main number | Families that finish five stories. We can't count it, because the page sends nothing out |
| Target | Five of ten people get one real story within seven days of getting the page |
| Support and roll back | Prashant, unless he names someone |
| Launch dates | Not set. Gate 1 comes first |

**Kill rule.** If fewer than five of ten come back with one real story in seven days, park it. "Lovely idea" does not count.
