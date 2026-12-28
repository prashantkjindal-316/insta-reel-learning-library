import csv
R='https://www.remento.co/remento-vs-storyworth';SW='https://welcome.storyworth.com/storyworth-vs-remento/';MB='https://marriagebiodataonline.com/';BS='https://biodatastudio.app/';CB='https://createmybiodata.com/';DU='https://desiutils.in/tools/biodata-for-marriage';OR='https://onlineresult.in/tools/exam-photo-resizer/ssc';TB='https://testbook.com/exam-photo-crop-resize-tool';YO='https://yoodli.ai/pricing';FR='https://www.finalroundai.com/pricing';HC='https://hiring.cafe';JR='https://jobright.ai/blog/hiringcafe-review-2026-features-pros-cons-and-alternatives/';HB='https://www.hyperbound.ai/pricing';ZI='https://pipeline.zoominfo.com/sales/hyperbound-review';LL='https://apps.apple.com/us/app/letterloop/id6468623700';FA='https://apps.apple.com/us/app/id1018182135';MJ='https://memoirji.com/blog/memoir-app/';O='Our own check'
H=['App','Area','What is wrong or missing in ours','What others do today','Source','What we will build','Size','Order','Status']
D={
'Every page':[
('Speed','Each private link is one lump of 1 to 2 MB, so the screen stays empty until it all lands','',O,'Small page first, pictures and 3D after. First words on screen from under 150 KB','Medium',1),
('Movement','A still photo with petals over it. Nothing answers your hand','',O,'Real 3D object on every page that you can turn, open or press. No recorded frames','Large',1),
('Visuals','A good photo on top, then a plain white form. Looks like two different sites','',O,'The object is the tool. What you type shows up on the thing itself, in the same scene','Large',1),
('Safety net','','',O,'Old phones and people who turn motion off get a still picture and every feature still works','Small',1)],
'The Tool Lane':[
('Speed','34 frames a second on a laptop here. Smooth is 60','',O,'One light 3D scene in place of 30 stacked pictures','Large',3),
('Movement','You scroll sideways past flat pictures','',O,'Walk the lane in real depth. Each object reacts when you point at it','Large',3),
('Content','Says seven tools but not which one is for you tonight','',O,'One line: what do you need tonight? It walks you to the right tool','Small',3)],
'Biodata':[
('Movement','The card at the top never changes. The real one is lower down, small and flat','Others show a live preview as you type',MB,'One 3D card in your hand that fills in as you type, turns over and opens','Large',1),
('Designs','6 designs','55 and more templates on one free site',MB,'Fewer but better: 12 designs with real foil and paper, each shown on the 3D card','Medium',1),
('Languages','Headings in English, Hindi, Marathi and Gujarati at most','Seven Indian languages',MB,'Check ours, then reach eight, each read by a person who speaks it before we claim it','Medium',2),
('Family details','No horoscope section','Kundli chart made from birth details',DU,'Optional rashi, nakshatra, gotra and manglik lines, hidden unless filled. No made up chart','Small',1),
('Sharing','Picture, PDF and text','Light PDF for WhatsApp',CB,'Two versions in one press: a full one for family, and a first look with no phone, address or income','Small',1),
('Sharing','Nothing for this','We found nobody who offers it',O,'Name of the family it was sent to, printed small at the bottom, so you know which copy got forwarded','Small',1),
('Price','Free','19 to 99 rupees a design',BS,'Stay free, no watermark. Printed copies could be the paid part later','None',9)],
'Right Size':[
('Setup','You must type width, height and KB yourself','Ready sizes for SSC, UPSC, IBPS and more',OR,'Ready sizes, each with a link to the official notice and the date we checked. If we could not check, we say so','Medium',1),
('More papers','Photo and signature','Thumb print and handwritten declaration too',TB,'Add thumb print and declaration','Small',1),
('Joining','Not there','Photo and signature joined with a name strip',OR,'Add it, with name and date under the photo','Small',1),
('Signing','Needs a photo of paper','Draw it with your finger',OR,'Draw it, but warn that some forms want pen on paper','Small',2),
('Proof','A needle and a stamp','Others only give you the file',O,'A plain check list before you save: size, KB, paper white, ink dark, nothing cut off','Small',1),
('Movement','Needle moves on a flat dial','',O,'Your own signature on a 3D form. The stamp only comes down when every check passes','Large',2)],
'Say It First':[
('Practice','Needs a Claude account to talk back','Yoodli: 5 free sessions for life, then from 8 dollars a month',YO,'A free round with no account: real questions, record yourself, listen back, mark yourself','Medium',1),
('Feedback','Marks from Claude only','Pace and filler words',YO,'Count seconds, long pauses and words like umm and basically, on your own phone','Medium',1),
('Fit','Four boxes about you','Reads your resume and the job post',FR,'Paste a job post and get the ten questions it is likely to lead to','Medium',2),
('Honesty','','Secret answers during a live interview',FR,'We will not build that. It is practice before, never whispering during','None',9),
('Movement','A photo of a microphone','',O,'A 3D microphone that moves with your real voice, and the room gets quieter as you improve','Large',2)],
'And Then What?':[
('Voice in the book','Voice is kept, but the printed book has no way to play it','A QR code on every page plays the voice',R,'One file for the family with the voice inside each page. It works without our server, so it cannot be switched off','Medium',1),
('Writing it down','You type the words later','Speech becomes a written chapter',R,'Live words while they talk, where the browser allows it, with Hindi. Say clearly that some browsers send the sound to Google','Medium',2),
('Photos','Photos can be added','A photo becomes the question',R,'Put an old photo in and get five questions about that day','Small',1),
('Weekly habit','You must remember to come back','One question a week by email or text',SW,'A calendar file with one question every Sunday. No server needed','Small',1),
('Family','You can send questions','Family members vote and react',R,'Everyone at home gets a link, asks one question, and it lands in the same trunk','Medium',2),
('Language','English, Hinglish, Hindi','Memoirji works in Hindi, first one free, then 60 dollars a year',MJ,'So Hindi alone is not special. Ours stays on your phone, free, and is made for sitting beside them','None',9),
('Movement','Half drawn film of a trunk opening','',O,'A real 3D trunk. You lift the lid, and each story you record puts one more thing inside','Large',1)],
'Job Junction':[
('Size','747 jobs from 35 companies','HiringCafe is huge and has no login',JR,'We cannot win on size. We win on India only, checked daily, and honest about old posts','None',9),
('Filters','Search and company','Salary, experience, shift, travel and more',JR,'Years of experience, city, work from home, fresher friendly','Medium',1),
('Old posts','We mark posts older than 90 days','We found no board that shows this up front',O,'Keep it and make it the headline: hide stale jobs with one switch','Small',1),
('Your list','Tickets for jobs you applied to','No tracker or match score, says a rival',JR,'Applied, heard back, interview, no. Plus a nudge after 7 days','Small',2),
('Fresh jobs','Saved list from 27 December','Updated through the day',HC,'Refresh by itself every morning on the public site. Needs hosting','Medium',4),
('Movement','A photo of a station sign','',O,'A real flip board that clatters to your search, and a train that pulls in with your matches','Large',2)],
'Pick Up':[
('Talking','You pick an answer or record one, but the customer cannot really hear you','A bot that talks back in 30 and more languages, Hindi too',ZI,'Free part: customer speaks out loud and you speak back. Real back and forth only inside Claude at first','Large',2),
('Customers','4 callers','45 ready calls on the free plan',HB,'12 Indian callers from real trades: coaching centre, tiles shop, clinic, wedding caterer','Medium',1),
('For the owner','Send a call by link, get the bill back','Score cards and team pages, price only on a sales call',HB,'One page where the owner drops in every bill and sees who struggles with what. No login','Medium',1),
('Follow up','Nothing after the call','Moves you to the call you fail at',ZI,'After a bad call, three short retries of only that moment','Small',1),
('Movement','A photo of a phone, moves at 49 frames','',O,'A 3D phone you pick up by dragging. It rings, shakes, and the cord stretches','Large',2)],
'First Chai':[
('Who writes','One person writes it all','Everyone answers a few questions',LL,'Parked for now. When we return: family sends one line each by link and it joins into one page','Medium',5),
('Paper','Picture for WhatsApp','Printed and posted, from 9.99 dollars a month',FA,'A page made for home printing in large letters for grandparents','Small',5),
('Movement','Half drawn film of a morning table','',O,'3D paper that unfolds, same method as the others','Medium',5)]}
rows=[(a,)+r+('To do' if r[6]!=9 else 'Decided',) for a,v in D.items() for r in v]
csv.writer(open('UPGRADES.csv','w',newline='')).writerows([H]+rows);print(len(rows))
import sys
if len(sys.argv)>1:
    from openpyxl import Workbook
    from openpyxl.styles import PatternFill,Alignment,Font
    from openpyxl.worksheet.datavalidation import DataValidation
    from openpyxl.worksheet.table import Table
    w=Workbook();s=w.active;s.title='What to fix';Z=[0,5,2,3,1,6,7,8,4];s.append([H[i] for i in Z])
    for r in rows:
        r=list(r);u=r[4];s.append([r[i] or None for i in Z])
        c=s.cell(s.max_row,9)
        if u.startswith('http'):c.hyperlink=u;c.value=u.split('/')[2].replace('www.','');c.font=Font(color='1155CC',underline='single')
    for c,x in zip('ABCDEFGHI',[120,360,290,260,110,80,70,90,170]):s.column_dimensions[c].width=x/7
    P={a:p for a,p in zip(D,['F3F3F3','DCE6F5','F9DDE3','DDE8FA','FBEBC8','DDEFEA','E7DDF3','F8DCD8','E2EEDC'])}
    for r in s.iter_rows(min_row=2):
        for c in r:c.alignment=Alignment(wrap_text=True,vertical='top')
        r[0].fill=PatternFill('solid',fgColor=P[r[0].value])
    for c in s[1]:c.fill=PatternFill('solid',fgColor='E6E6E6')
    n=s.max_row;v=DataValidation(type='list',formula1='"To do,Doing,Done,Decided"');s.add_data_validation(v);v.add(f'H2:H{n}')
    s.add_table(Table(displayName='Fixes',ref=f'A1:I{n}'));s.freeze_panes='B2';w.save(sys.argv[1])
