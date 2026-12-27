from pathlib import Path
lines = Path("v1/coded.txt").read_text().splitlines()
edits = {
'230':'232 DC 20 12 - l n Direct throw into area. Keeper has ball within five seconds.',
'233':'232 DA 20 12 - t ? Long throw by No. 12. AS 15:58 fills cut. First contact unclear.',
'1189':'1192 NA 8 - - f ? Release time estimated. After replay, ball drops into box and is cleared. First contact unclear.',
'1752':'1752 NC 10 - - l y Red thrower sends ball back beyond halfway. Nepal retain through defence. Length estimated.',
'2264':'2267 DA 25 - - c n Near-post ball hits side netting untouched. Shot versus cross unclear.',
'3912':'',
'4693':'4693 NA 18 4 - f n Bangladesh win header outside box. Intended depth unclear.',
'5128':'5128 NC 10 - - ? ? Likely Nepal throw during substitution cut on both feeds. Time estimated. Length and retention unclear.',
'6483':'6483 DA 16 - - c n Wide ball headed away inside area by Nepal No. 32 ahead of runner.'
}
added = """251 NA 1 10 - c n Magar crosses from near touchline. Bangladesh clear at edge of box.
883 NB 15 - 11 t n Leg challenge on Rakib near far touchline. Referee points left. Bangladesh restart.
901 DB 20 - - o n Arm contact as ball drops. Assistant flags and Nepal keeper restarts. Exact infringement unclear.
1068 NC 20 - 10 l n Throw towards Magar near halfway. Length estimated. Bangladesh control at five seconds.
2260 NB 18 12 - h n No. 12 holds runner from behind. Referee signals advantage as Biplu advances.""".splitlines()
events = [edits.get(x.split()[0],x) for x in lines if x.strip()] + added
events = sorted(filter(None,events),key=lambda x:int(x.split()[0].replace('a',''))-(724 if x.startswith('a') else 0))
Path('coded.txt').write_text('\n'.join(events)+'\n')
p=Path('v1/prepare.py').read_text()
p='\n'.join(x for x in p.splitlines() if not any(x.startswith(" if src=='"+s+"'") for s in ['3912','1189','1752','233']))
p=p.replace("'233','1189','2264','3912','5128','6483','4693','1752'","'2267','5128','4693'").replace('second review pending','member checks pending')
Path('prepare.py').write_text(p+'\n')


