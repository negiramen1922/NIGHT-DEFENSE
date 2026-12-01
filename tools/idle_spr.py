# 放置版（idle/）で使う絵を、試作版の NDSPR から抜き出して idle/spr.js に書く
import json
s=open('proto/index.html').read()
i=s.index('const NDSPR=');j=s.index('\n',i)
d=json.loads(s[i+len('const NDSPR='):j].rstrip().rstrip(';'))
out={'enemies':d['enemies'],
     'units':{k:d['units'][k] for k in ['archer','pawn','heavy','wizard','h_arch','guard']},
     'buildings':{k:d['buildings'][k] for k in ['castle1','castle2','castle3','castle4','castle5','brazier','apart','farm','tavern','market','barracks','lab','tower1','tower2','tower3','miner','quarry','magetower','train']},
     'projectiles':{k:d['projectiles'][k] for k in ['arrow','fireball','arrow_goblin']}}
open('idle/spr.js','w').write('const SPRD='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
print('ok',len(json.dumps(out)))
