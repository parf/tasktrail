import json,pathlib
R=pathlib.Path(__file__).resolve().parent; S=R/'slides'
order=['cover','problem','picture','place','person','baton','states','living','gate','answer','learn','law','metrics','rule']
json.dump({"v":5,"createdOnFiles":{"v":1,"at":"2026-12-23T04:26:02Z"},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},
"title":"tasktrail: the idea","cover":"cover","order":order,
"sections":{"s1":{"description":"Why: what gets in the way today, and the big picture","start":"cover"},"s2":{"description":"How it works: its place, the person, handoffs, states, the living task","start":"place"},"s3":{"description":"What is worth doing: checking questions and answers, the constitution, metrics, the main rule","start":"gate"}},
"faces":{"golos-text":{"family":"Golos Text","href":"https://fonts.googleapis.com/css2?family=Golos+Text:wght@400..800&display=swap"},"jetbrains-mono":{"family":"JetBrains Mono","href":"https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400..700&display=swap"}},
"designSystems":[]},open(R/'deck.json','w'),ensure_ascii=False,indent=1)
(R/'deck.css').write_text('''section { padding:128px; background:#F7F8FC; color:#1B1F3B; font-family:'Golos Text', Arial, sans-serif; }
section.dark { background:#1A237E; color:#F7F8FC; }
section.sun { background:#FDB322; color:#1B1F3B; }
h1 { margin:0; font-size:176px; font-weight:800; line-height:1; letter-spacing:-0.03em; }
h2 { margin:0; font-size:60px; font-weight:700; line-height:1.1; letter-spacing:-0.01em; color:#1A237E; }
h3 { margin:0; font-size:28px; font-weight:700; line-height:1.25; }
p { margin:0; font-size:28px; line-height:1.4; }
.small { font-size:24px; line-height:1.3; }
.big { font-size:36px; line-height:1.35; }
.soft { color:#4A5072; }
.mono { font-family:'JetBrains Mono', 'Courier New', monospace; font-size:24px; line-height:1.3; }
.host { position:relative; width:1664px; margin-top:44px; }
.node { position:absolute; box-sizing:border-box; padding:20px; background:#E0E7FF; border-radius:20px; display:flex; flex-direction:column; justify-content:center; gap:6px; }
.node.ink { background:#1A237E; color:#F7F8FC; }
.node.sun { background:#FDB322; }
.node.line { background:#FFFEFB; border:3px solid #304EFC; }
.label { position:absolute; font-size:24px; line-height:1.3; color:#4A5072; }
.note { margin-top:32px; font-size:36px; line-height:1.35; font-weight:600; color:#1A237E; }
''')
def w(i,cls,body,notes): (S/f'{i}.html').write_text(f'<section id="{i}" class="{cls}" data-transition="fade">\n{body}\n<aside>{notes}</aside>\n</section>\n')
def c(x1,y1,x2,y2,head='end',col='#304EFC'): return f'<x-connector x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" head="{head}" style="color:{col}; border-width:4px"></x-connector>'
def node(x,y,wd,h,t,d='',k=''): return f'<div class="node {k}" style="left:{x}px; top:{y}px; width:{wd}px; height:{h}px"><h3>{t}</h3>'+(f'<p class="small">{d}</p>' if d else '')+'</div>'

w('cover','dark','''<svg data-alt="decorative" style="position:absolute; left:0; top:0" width="1920" height="1080" viewBox="0 0 1920 1080">
<path d="M -20 940 C 220 940 260 760 460 760 S 720 930 940 900 S 1180 560 1400 560 S 1620 330 1940 250" fill="none" stroke="#5C6BE8" stroke-width="10" stroke-linecap="round" stroke-dasharray="2 26"/>
<circle cx="460" cy="760" r="22" fill="#E0E7FF"/><circle cx="940" cy="900" r="22" fill="#E0E7FF"/><circle cx="1400" cy="560" r="64" fill="none" stroke="#FDB322" stroke-width="6"/><circle cx="1400" cy="560" r="38" fill="#FDB322"/><circle cx="1725" cy="350" r="22" fill="none" stroke="#E0E7FF" stroke-width="6"/>
</svg>
<h1>tasktrail</h1>
<p class="big" style="margin-top:36px; width:1000px">The trail of a task, from a person to AI agents and back. Nothing gets lost, and nobody holds anybody up.</p>''',
'This is an idea, not a finished product. It is about how people and AI agents run tasks together.')

w('problem','','''<h2>Work takes hours, waiting takes days</h2>
<p class="small soft" style="margin-top:44px">Example of one task: agents did it in 2 hours, then waited three days to hear what color the button should be</p>
<div style="display:flex; width:1664px; margin-top:16px; gap:6px">
<div style="width:45px; height:132px; background:#FDB322; border-radius:12px"></div>
<div style="flex:1; height:132px; box-sizing:border-box; padding:0 36px; background:#C9D3FB; border-radius:12px; display:flex; align-items:center"><p class="big" style="font-weight:700; color:#1A237E">3 days: waiting for one person</p></div>
</div>
<p class="small" style="margin-top:12px; font-weight:600">2 hours of work</p>
<div style="display:grid; grid-template-columns:1fr 1fr; column-gap:96px; row-gap:56px; margin-top:64px">
<div><h3 style="font-size:36px">Questions sit in the wrong place</h3><p class="soft" style="font-size:32px; margin-top:10px">The agent asked in its own tab, and the person never opened it.</p></div>
<div><h3 style="font-size:36px">Comments go stale</h3><p class="soft" style="font-size:32px; margin-top:10px">The plan changed, and half of the comments are no longer true.</p></div>
<div><h3 style="font-size:36px">One status is not enough</h3><p class="soft" style="font-size:32px; margin-top:10px">“Done”, “tested” and “live” are three different things.</p></div>
<div><h3 style="font-size:36px">Questions about trifles</h3><p class="soft" style="font-size:32px; margin-top:10px">The agent calls a person when it could have checked by itself.</p></div>
</div>''','The figures on the bar are an example, not a measurement. The point: waiting and lost questions slow us down, not the agents.')

b=''.join(node(x,240,256,180,t,d,k) for x,t,d,k in ((0,'Inputs','Linear, Slack, Telegram, email, a call',''),(352,'Sorting','AI works out who asks for what',''),(704,'Task','tags, states, who is responsible','sun'),(1056,'Cloud','agents: code, tests, review',''),(1408,'Report','what is done, commits, what is put off','')))
b+=node(704,0,608,120,'Person','decides what only a person can decide','ink')
b+=''.join(c(x,330,x+96,330) for x in (256,608,960,1312))+c(832,120,832,240,'both')+c(1184,120,1184,240,'both')
b+=c(1184,420,1184,490,'none')+c(1184,490,832,490,'none')+c(832,490,832,420)
b+=c(1536,420,1536,610,'none','#8A93C9')+c(1536,610,128,610,'none','#8A93C9')+c(128,610,128,420,'end','#8A93C9')
b+='<p class="label" style="left:848px; top:504px; width:320px; text-align:center">the result moves the task forward</p><p class="label" style="left:432px; top:624px; width:800px; text-align:center">the report goes back to where the request came from</p>'
w('picture','','<h2>The whole idea in one picture</h2>\n<div class="host" style="height:670px">'+b+'</div>','A request comes through any channel. AI sorts it, the task gets its states, a cloud of agents does the work. A person appears only where nobody else can decide. The report returns to the same channel.')

b='<div style="position:absolute; left:0; top:0; width:1664px; height:200px; box-sizing:border-box; padding:32px; background:#E9ECF7; border-radius:24px"><h3>People see</h3><p class="small soft" style="width:260px">Linear, Jira, Asana, Notion, Slack</p></div>'
b+='<div style="position:absolute; left:0; top:248px; width:1664px; height:344px; box-sizing:border-box; padding:32px; background:#1A237E; color:#F7F8FC; border-radius:24px"><h3>tasktrail</h3><p class="small" style="width:250px">small tasks, handoffs, commits</p></div>'
b+=node(772,36,460,124,'Big task','2 of 4 parts done','line')
def part(x,t,a,m): return f'<div class="node" style="left:{x}px; top:312px; width:292px; height:232px; color:#1B1F3B; gap:14px"><h3>{t}</h3><p class="small" style="font-weight:600; color:#304EFC">{a}</p><p class="mono soft">{m}</p></div>'
b+=part(308,'Parser','done','commit a1b2c3d')+part(652,'Tests','done','commit e4f5a6b')+part(996,'Coordinates','in review','commit c7d8e9f')+part(1340,'Release','waits for a person','needs a “yes”')
b+=c(1002,160,1002,224,'none','#7F92FF')+c(454,224,1486,224,'none','#7F92FF')+''.join(c(x,224,x,312,'end','#7F92FF') for x in (454,798,1142,1486))
w('place','','<h2>Works with Linear, does not replace it</h2>\n<div class="host" style="height:592px">'+b+'</div>\n<p class="note">“Done” at the top means every part is closed and no commit is lost.</p>','The big task stays in the system people already use. Inside, it is split into parts that tasktrail runs. The names and commit numbers on the slide are examples.')

w('person','','''<h2 style="width:980px">Everything that waits for you, in one list</h2>
<div style="width:960px; margin-top:64px; display:flex; flex-direction:column; gap:52px">
<div><h3 style="font-size:36px">The question finds the person</h3><p class="soft" style="font-size:32px; margin-top:10px">Urgent ones come at once: Telegram, an iPhone notification. The rest comes in one batch at a good time.</p></div>
<div><h3 style="font-size:36px">You see what is blocked</h3><p class="soft" style="font-size:32px; margin-top:10px">What holds up the most work is on top.</p></div>
<div><h3 style="font-size:36px">One tap to answer</h3><p class="soft" style="font-size:32px; margin-top:10px">Options are ready, one is recommended, or write your own. Once answered, the question is gone and the knowledge stays in the task.</p></div>
</div>
<div style="position:absolute; left:1260px; top:108px; width:500px; height:864px; box-sizing:border-box; padding:52px 28px 36px; background:#1A237E; border-radius:64px; display:flex; flex-direction:column; gap:20px">
<p class="small" style="color:#C9D3FB">Waiting for you: 3</p>
<div style="box-sizing:border-box; width:444px; padding:28px; background:#F7F8FC; border-radius:28px; display:flex; flex-direction:column; gap:16px">
<p class="small" style="color:#304EFC; font-weight:600">Task 555 · waiting 2 hours, holds up 3 parts</p>
<p style="font-weight:600; line-height:1.3">Pages of 41,000 listings crash. Fix it? One hour of work.</p>
<div style="box-sizing:border-box; padding:16px 20px; background:#FDB322; border-radius:16px"><p class="small" style="font-weight:700">Yes, fix it (recommended)</p></div>
<div style="box-sizing:border-box; padding:16px 20px; background:#E0E7FF; border-radius:16px"><p class="small" style="font-weight:600; color:#1A237E">Just hide the pages</p></div>
<div style="box-sizing:border-box; padding:16px 20px; background:#E0E7FF; border-radius:16px"><p class="small" style="font-weight:600; color:#1A237E">Your own answer…</p></div>
</div>
<div style="box-sizing:border-box; width:444px; padding:22px 28px; background:#2C3799; color:#F7F8FC; border-radius:28px"><p class="small" style="font-weight:600">Release to production?</p><p class="small" style="color:#C9D3FB">done, tested</p></div>
<div style="box-sizing:border-box; width:444px; padding:22px 28px; background:#2C3799; color:#F7F8FC; border-radius:28px"><p class="small" style="font-weight:600">Fold 12 old comments?</p><p class="small" style="color:#C9D3FB">not urgent</p></div>
</div>''','The screen is an example. A person sees a short list, not dozens of tabs. Production, deletion and money always need a person’s permission.')

b=node(0,110,296,150,'Requester','“here is what I need”')+node(456,110,296,150,'Implementer','“working on it”','sun')+node(912,110,296,150,'QA','“checking”')+node(1368,110,296,150,'Requester','“yes, that’s it”')
b+=node(456,430,296,120,'Expert','only gives answers','line')
b+=''.join(c(x,185,x+160,185) for x in (296,752,1208))+c(604,260,604,430,'both')
b+='<p class="label" style="left:456px; top:52px; width:296px; text-align:center; font-weight:700; color:#1B1F3B">responsible now</p><p class="label" style="left:628px; top:328px; width:220px">question and answer</p>'
b+='<div style="position:absolute; left:912px; top:400px; width:752px"><p class="big" style="font-weight:600; color:#1A237E">Until the next one accepts the task, the previous one is responsible. It always belongs to someone.</p><p class="soft" style="margin-top:16px">Any role can be taken by a person or an agent.</p></div>'
w('baton','','<h2>Many take part, one is responsible</h2>\n<p class="big soft" style="margin-top:20px">Responsibility is a relay baton: you always see who holds it and where the task is stuck.</p>\n<div class="host" style="height:570px">'+b+'</div>','Roles last to the end, the baton moves. The expert was asked and answered, but did not take over the task.')

rows=(('work',('new','queued','in progress','done'),3),('review',('waiting','in progress','sent back','passed'),3),('deploy',('waiting','on stage','live','verified'),0),('waits',('a person','an agent','an event','a date'),0))
g=''
for n,vs,k in rows:
    g+=f'<div style="display:flex; gap:16px; align-items:center"><p class="mono" style="width:200px; font-size:28px; font-weight:700; color:#304EFC">{n}</p>'+''.join(f'<div style="flex:1; height:84px; box-sizing:border-box; background:{"#FDB322" if i==k else "#E9ECF7"}; border-radius:16px; display:flex; align-items:center; justify-content:center"><p style="font-weight:{700 if i==k else 400}; color:{"#1B1F3B" if i==k else "#4A5072"}">{v}</p></div>' for i,v in enumerate(vs))+'</div>'
ar='<x-connector style="width:72px; height:20px; color:#304EFC; border-width:4px"></x-connector>'
step=lambda t:f'<div style="flex:1; box-sizing:border-box; padding:22px 28px; background:#1A237E; color:#F7F8FC; border-radius:20px"><p style="font-weight:600">{t}</p></div>'
w('states','','<h2>Many states at once</h2>\n<p class="big soft" style="margin-top:20px">One task: done, reviewed, waiting for release and for a person’s “yes”. Each row is a tag with its own states.</p>\n<div style="display:flex; flex-direction:column; gap:14px; margin-top:36px">'+g+'</div>\n<h3 style="margin-top:40px; font-size:36px; color:#1A237E">Every change of state starts automation</h3>\n<div style="display:flex; align-items:center; gap:12px; margin-top:20px">'+step('Review: “sent back”')+ar+step('Work: “in progress” again')+ar+step('Back to the implementer')+'</div>','This is the main difference from Linear, where a task has one status. The set of tags is a draft and can grow. Automation also starts when a task stands still for too long.')

com=('Maybe red?','Red is easier to see','And on a phone?','Red means error here','Blue, then','OK')
left=''.join(f'<div style="box-sizing:border-box; width:{wd}px; margin-left:{ml}px; padding:18px 26px; background:#E9ECF7; border-radius:24px"><p class="small" style="color:#5F6688">{t}</p></div>' for t,wd,ml in zip(com,(300,380,360,390,250,110),(0,120,20,110,0,390)))
r=''.join(f'<div style="display:flex; gap:28px"><p style="width:190px; font-weight:700; color:{col}">{a}</p><p style="flex:1">{d}</p></div>' for a,d,col in (('Goal','a payment button on the listing page','#1A237E'),('Decided','blue, phones only','#1A237E'),('Rejected','red: it is our error color','#5F6688'),('Open','the button text, waiting for Kate','#304EFC'),('Left to do','layout and tests','#1A237E')))
w('living','','<h2>A task is its meaning, not its comments</h2>\n<div style="display:flex; align-items:center; gap:36px; margin-top:56px"><div style="width:520px; display:flex; flex-direction:column; gap:16px">'+left+'</div><x-connector style="width:100px; height:20px; color:#304EFC; border-width:5px"></x-connector><div style="flex:1; box-sizing:border-box; padding:48px; background:#FFFEFB; border:3px solid #304EFC; border-radius:28px; display:flex; flex-direction:column; gap:26px">'+r+'</div></div>\n<p class="note" style="margin-top:56px">AI keeps this page fresh. It tidies the obvious, suggests when in doubt, and never quietly changes the goal.</p>','The comments stay in the archive, but nobody has to read them. What was rejected is kept in one line, so nobody suggests it again.')

gs=(('Can you find out yourself?','Go and check'),('Impact not measured?','Measure it first'),('Impact negligible?','Drop it'),('Harmless and easy to undo?','Just do it'))
b=''.join(f'<div style="box-sizing:border-box; width:{1664-i*150}px; padding:18px 40px; background:{["#E0E7FF","#C9D3FB","#AEBBF8","#94A4F4"][i]}; border-radius:20px; display:flex; justify-content:space-between; align-items:center"><p class="big" style="font-weight:600">{q}</p><p style="font-weight:600; color:#1A237E">{a}</p></div>' for i,(q,a) in enumerate(gs))
b+='<div style="box-sizing:border-box; width:1064px; padding:24px 40px; background:#FDB322; border-radius:20px"><p class="big" style="font-weight:700; text-align:center">It reaches a person, with the numbers</p></div>'
w('gate','','<h2>Pointless questions never reach a person</h2>\n<p class="big soft" style="margin-top:20px">Every question is first checked by another agent, not the one who asks.</p>\n<div style="display:flex; flex-direction:column; align-items:center; gap:12px; margin-top:36px">'+b+'</div>\n<p class="note">What was filtered out is kept in one list: one tap brings a question back.</p>','The same filter stands before work: is it worth doing at all? After the work, we compare the promise with the result.')

rows=(('Clear','“Blue”','Does it at once, no “did I get you right?”','#E0E7FF'),('Vague','“Like on the home page”','“I take it as blue. Doing it.” One tap to correct','#C9D3FB'),('Off the point','“Yes, we need it”','Asks again: simpler, with a picture, only once','#FDB322'))
b=''.join(f'<div style="display:flex; align-items:center; gap:24px"><div style="width:560px; height:132px; box-sizing:border-box; padding:0 32px; background:{col}; border-radius:20px; display:flex; flex-direction:column; justify-content:center; gap:4px"><p class="small" style="font-weight:600">{k}</p><p class="big" style="font-weight:700">{a}</p></div><x-connector style="width:90px; height:20px; color:#304EFC; border-width:5px"></x-connector><p class="big" style="flex:1; font-weight:600">{d}</p></div>' for k,a,d,col in rows)
w('answer','','<h2>Answers are checked too</h2>\n<p class="big soft" style="margin-top:20px">Sometimes the question is unclear, and the person answers something else.</p>\n<p style="margin-top:40px; font-weight:600">Example. The agent asked: “What color is the payment button?”</p>\n<div style="display:flex; flex-direction:column; gap:20px; margin-top:20px">'+b+'</div>\n<p class="note">We check whether we understood the answer, not whether the person is right.</p>','If the answer is off the point, blame the question first. What can’t be undone always waits for a clear “yes”. A new task or a changed goal inside an answer is not lost.')

b=node(0,120,280,140,'Goal','a clean archive')+node(420,120,330,140,'Person’s answer','“yes, clean it up”','sun')
b+=node(960,0,704,150,'We planned','The original email is never lost. Article 4','line')+node(960,230,704,150,'We are getting','Emails older than a year are erased for good','ink')
b+=c(280,190,420,190)+c(750,190,850,190,'none')+c(850,75,850,305,'none')+c(850,75,960,75)+c(850,305,960,305)
b+='<p class="label" style="left:420px; top:276px; width:400px; font-weight:600; color:#1B1F3B">this is where they split</p>'
ex=''.join(f'<div style="flex:1; box-sizing:border-box; padding:24px 28px; background:{col}; border-radius:20px"><h3>{h}</h3><p class="small" style="margin-top:6px">{d}</p></div>' for h,d,col in (('Go back to the plan','the agent recommends this','#FDB322'),('Change the plan openly','decided by whoever approved it','#E0E7FF'),('Write an exception into the law','only the owner decides','#E0E7FF')))
w('law','','<h2>Led away from the plan? Stop</h2>\n<p class="big soft" style="margin-top:20px">A project has its law, the constitution. A contradiction is shown, not smoothed over.</p>\n<div class="host" style="height:380px">'+b+'</div>\n<div style="display:flex; gap:24px; margin-top:44px">'+ex+'</div>\n<p class="note">Only the disputed part stops. The rest of the work goes on.</p>','Each step can be sensible, and together they still lead to the wrong place. So we compare with the start: the law, the goal, the decisions. This applies to the owner’s answers too. After the choice, everything that grew from the wrong step is checked again. The example on the slide is made up.')

rl=''.join(f'<div style="box-sizing:border-box; padding:20px 28px; background:#E0E7FF; border-radius:16px; display:flex; justify-content:space-between; align-items:center; gap:24px"><p style="font-weight:600">{x}</p><p class="small soft">{y}</p></div>' for x,y in (('Buttons are always blue','6 questions saved'),('Release to stage without asking','14 questions saved'),('Fix small typos on your own','9 questions saved')))
bars=''.join(f'<div style="flex:1; display:flex; flex-direction:column; gap:8px"><div style="height:{h}px; background:{"#FDB322" if i==5 else "#94A4F4"}; border-radius:12px"></div><p class="small soft" style="text-align:center">week {i+1}</p></div>' for i,h in enumerate((150,118,88,62,42,28)))
w('learn','','<h2>An answer becomes a rule</h2>\n<p class="big soft" style="margin-top:20px">Answer once, and nobody asks again. Every rule is visible and can be switched off.</p>\n<div style="display:flex; align-items:center; gap:28px; margin-top:40px"><div style="width:520px; box-sizing:border-box; padding:36px; background:#1A237E; color:#F7F8FC; border-radius:28px; display:flex; flex-direction:column; gap:18px"><p style="font-weight:600">Make the button blue?</p><div style="box-sizing:border-box; padding:16px 20px; background:#FDB322; color:#1B1F3B; border-radius:16px"><p class="small" style="font-weight:700">Yes, and keep it as a rule</p></div><div style="box-sizing:border-box; padding:16px 20px; background:#E0E7FF; color:#1A237E; border-radius:16px"><p class="small" style="font-weight:600">Yes, just this time</p></div></div><x-connector style="width:90px; height:20px; color:#304EFC; border-width:5px"></x-connector><div style="flex:1; display:flex; flex-direction:column; gap:14px">'+rl+'</div></div>\n<p style="margin-top:44px; font-weight:600">Fewer questions to people every week <span style="font-weight:400; color:#4A5072">(a goal, not a measurement; the numbers in the rules are examples)</span></p>\n<div style="display:flex; align-items:flex-end; gap:20px; margin-top:16px; height:196px">'+bars+'</div>','This is the reason to stay: the list gets shorter, not longer. No rule opens production, deletion or money, a person is always needed there. The numbers on the slide are examples.')

ms=(('Impact','What will it give us?','whether to do it at all'),('Cost','How much time and money?','whether it is worth it'),('Urgency','What do we lose by waiting?','when to do it'),('Risk','What can break, can we undo it?','how many checks'),('Clarity','Is it obvious what to do?','start or find out more'),('Human involvement','Who do we wait for, how long?','how to avoid the wait'))
tr=''.join('<tr>'+''.join(f'<td style="padding:17px 24px; border-bottom:2px solid #D5DAF0; {"background:#FDB322; " if i==5 else ""}font-size:28px; {"font-weight:700" if j==0 else ""}">{v}</td>' for j,v in enumerate(m))+'</tr>' for i,m in enumerate(ms))
w('metrics','','<h2>Six metrics, each decides one thing</h2>\n<table style="width:1664px; margin-top:44px; border-collapse:collapse"><tr>'+''.join(f'<th style="width:{x}px; padding:14px 24px; text-align:left; font-size:24px; color:#4A5072; border-bottom:3px solid #1A237E">{h}</th>' for h,x in (('Metric',400),('Question',704),('Decides',560)))+'</tr>'+tr+'</table>\n<p class="note">Agents set the metrics, people fill in nothing. A person’s word outranks any metric.</p>','Agents revise the metrics after review and after the result. There is no total score: a big risk must not hide behind a big impact. Human involvement is highlighted so that we ask less often and earlier.')

w('rule','sun','''<p style="font-weight:700">One rule for everything</p>
<div style="display:flex; flex-direction:column; gap:52px; margin-top:120px">
<p style="font-size:84px; font-weight:800; line-height:1.1; letter-spacing:-0.02em">Clear? Do it.</p>
<p style="font-size:84px; font-weight:800; line-height:1.1; letter-spacing:-0.02em">In doubt? Suggest.</p>
<p style="font-size:84px; font-weight:800; line-height:1.1; letter-spacing:-0.02em">Can’t be undone? Wait for a person.</p>
</div>
<p class="big" style="margin-top:120px; width:1200px">Agents work at full speed, and the person stays in charge without holding anyone up.</p>''','If you remember one thing from this deck, let it be this.')

# local preview
js='''document.querySelectorAll('x-connector').forEach(e=>{const st=getComputedStyle(e),w=parseFloat(st.borderTopWidth)||4,col=st.color,g=k=>parseFloat(e.getAttribute(k));let x1=g('x1'),y1=g('y1'),x2=g('x2'),y2=g('y2');const s=document.createElementNS('http://www.w3.org/2000/svg','svg');const h=e.getAttribute('head')||'end';if(isNaN(x1)){const W=e.offsetWidth||72;x1=0;y1=10;x2=W;y2=10;s.setAttribute('width',W);s.setAttribute('height',20)}else{s.style.cssText='position:absolute;left:0;top:0;overflow:visible';s.setAttribute('width',1);s.setAttribute('height',1)}s.style.overflow='visible';const a=Math.atan2(y2-y1,x2-x1),L=4*4;const hd=(x,y,a)=>`<path fill="${col}" d="M${x} ${y} L${x-L*Math.cos(a-.45)} ${y-L*Math.sin(a-.45)} L${x-L*Math.cos(a+.45)} ${y-L*Math.sin(a+.45)}Z"/>`;s.innerHTML=`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${col}" stroke-width="4"/>`+(h!='none'?hd(x2,y2,a):'')+(h=='both'?hd(x1,y1,a+Math.PI):'');e.replaceWith(s)})'''
pre=R.parents[2]/'tmp'; pre.mkdir(exist_ok=True)
(pre/'all.html').write_text('<!doctype html><meta charset=utf-8><link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Golos+Text:wght@400..800&family=JetBrains+Mono:wght@400..700"><style>body{margin:0}aside{display:none}section{position:relative;width:1920px;height:1080px;box-sizing:border-box;overflow:hidden}x-connector{display:block;border:0 solid}'+(R/'deck.css').read_text()+'</style>'+''.join((S/f'{i}.html').read_text() for i in order)+'<script>'+js+'</script>')
