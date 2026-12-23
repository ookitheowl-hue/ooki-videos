# Let op: de stem spelt "Brrr" en "Shh" letter voor letter; gebruik die woorden niet.
import sys,os,json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from ooki_audio import *
import dieren
_=None
T=Track(300); SND={k:dieren.geluid(k) for k in dieren.FN}
now=0; EV=[]; SEC=[]; QUIET=[]; CUE={}   # EV: [tijd, dier, duur]; CUE: naam -> tijd voor het beeld
def say_(txt,sp=.93,gap=.35):
    global now
    assert T.speak([(now,txt,sp)]); e=np.where(abs(T.voice)>.004)[0][-1]/SR; print(round(now,2),round(e,2),txt); now=e+gap
def snd(k,g=.5,gap=.4,q=True):
    global now
    x=SND[k]; T.sound(now,x,g); d=len(x)/SR; EV.append([round(now,3),k,round(d,3)])
    if q: QUIET.append((now-.3,now+d))
    now+=d+gap
def wait(d): 
    global now
    QUIET.append((now,now+d)); now+=d
def cue(n): CUE[n]=round(now,3)
def ding(t,tr=0):
    for q,p in enumerate((76,79,84)): T.note(t+q*.09,p+tr,.12,.4)
def end(name,extra=.4):
    global now
    now=2*np.ceil((now+extra)/2); SEC.append([name,float(now)]); now+=.8
# intro
now=.7; say_("Hello, friends! I'm Ooki, the owl!",.95); cue('titel'); say_("Today, let's learn animal sounds!",.95)
say_("Are your ears ready? Let's listen!",.95); end('intro')
# koe
say_("Here we are at the farm!",.95); say_("Let's be quiet! Someone is behind the barn. Listen!",.93); cue('koe_g'); snd('cow'); say_("Who is that?"); wait(3)
cue('koe'); ding(now); say_("It's a cow! Hello, cow!"); say_("The cow says, moo!",.88,.25); snd('cow'); say_("Can you say moo?",.9); wait(3)
say_("Great mooing!",.92); say_("Cows love to eat green grass. Munch, munch!",.95); cue('koe_eet'); now+=1.2; end('koe')
# hond
say_("Look! There's a little red house in the garden!",.95); say_("Who lives here? Listen!",.93); snd('dog'); say_("Do you know who it is?"); wait(3)
cue('hond'); ding(now,2); say_("Yes! It's a dog!"); say_("The dog says, woof, woof!",.9,.25); snd('dog'); say_("Now you! Say woof, woof!",.9); wait(3)
say_("Good job! Look, the dog wants to play ball!",.95); cue('bal'); now+=4.2; say_("Hop, hop! What a happy dog!",.95); end('hond')
# kat
say_("Now we are inside. It's nice and warm!",.93); say_("Look! The basket is moving! Listen!",.93); snd('cat',.42); say_("Who is in the basket?"); wait(3)
cue('kat'); ding(now,4); say_("Peekaboo! It's a cat!"); say_("The cat says, meow!",.88,.25); snd('cat',.42); say_("Can you say meow?",.9); wait(3)
say_("So sweet! Now the cat is sleepy.",.9); cue('slaap'); say_("Good night, little cat!",.85); now+=1.6; end('kat')
# schaap
say_("Ooh! It's snowing outside!",.95); say_("I see a big, white snowball. Or is it?",.93); snd('sheep',.45); say_("Can a snowball talk? Who is it?",.93); wait(3)
cue('schaap'); ding(now); say_("It's a sheep! A soft, fluffy sheep!"); say_("The sheep says, baa!",.88,.25); snd('sheep',.45); say_("Your turn! Say baa!",.9); wait(3)
say_("Wonderful! Sheep have warm, woolly coats.",.93); say_("They are cozy in the snow!",.93); now+=.8; end('schaap')
# kikker
say_("Splish, splash! We are at the pond!",.95); say_("Someone is hiding under the water. Listen!",.93); snd('frog',.45); say_("Who can it be?"); wait(3)
cue('kikker'); ding(now,2); say_("It's a frog! A little green frog!"); say_("The frog says, ribbit!",.88,.25); snd('frog',.45); say_("Can you say ribbit?",.9); wait(3)
say_("Super! Now watch the frog jump!",.95); cue('spring')
for i in range(3): T.pop(now+.1+1.2*i); T.pop(now+.8+1.2*i); now+=1.2
now+=.3; say_("Hop, hop, hop! Great jumping!",.95); end('kikker')
# quiz
say_("Look! All our animal friends are here!",.95); say_("Let's play a game! Who makes this sound?",.95); QZ=[]
for k,a in (('dog',"Yes! It's the dog!"),('sheep',"Good job! It's the sheep!"),('frog',"Yay! It's the frog!"),('cow',"Wow! It's the cow!"),('cat',"Hooray! It's the cat!")):
    snd(k,.45,.2); wait(3); QZ.append([k,round(now,3)]); ding(now,2); say_(a,.95,.7)
say_("You know all the animals!",.95); end('quiz')
# dierenkoor
say_("Now let's all sing together!",.95); now=float(np.ceil(now*2)/2); cue('koor')
for r in range(2):
    for k in ('cow','dog','cat','sheep','frog'): t0=now; snd(k,.4,0,False); now=max(t0+(2 if k=='cow' else 1.5),now)
say_("And what do I say? Hoo, hoo!",.9,.6); cue('oehoe'); end('koor')
say_("Great job, friends!",.92,.5); cue('dag'); say_("Bye bye! See you next time!",.92); now+=2.8; end('dag',0)
DUR=SEC[-1][1]; print('duur',DUR,SEC)
T.dur=DUR;T.N=int(DUR*SR);T.voice=T.voice[:T.N]
MU={ # transpositie, akkoorden, eigen melodieen (8 noten per maat van 2 s), rustig
 'intro':(0,['C','Am','Dm','G'],[[79,_,76,_,72,74,76,_],[81,_,76,_,72,_,69,_],[74,77,_,81,_,77,74,_],[79,_,_,74,71,_,74,_]],0),
 'koe':(-2,['C','F','G','C'],[[72,_,_,67,72,_,74,76],[77,_,_,72,69,_,72,_],[74,_,71,_,67,_,74,_],[76,_,74,_,72,_,_,_]],0),
 'hond':(3,['C','G','Am','F','C','F','G','C'],[[72,76,_,76,79,_,76,_],[74,_,79,_,_,74,71,_],[76,_,72,76,_,81,_,_],[77,_,_,81,77,_,72,_],[79,_,76,_,79,_,84,_],[81,_,77,_,_,72,77,_],[74,79,_,74,_,71,_,_],[72,_,_,79,72,_,_,_]],0),
 'kat':(-4,['F','C','Dm','G'],[[77,_,_,_,72,_,_,_],[76,_,_,79,_,_,_,_],[74,_,_,_,77,_,_,_],[74,_,71,_,_,_,_,_]],1),
 'schaap':(5,['Am','F','C','G'],[[84,_,_,81,_,_,76,_],[81,_,_,77,_,_,72,_],[79,_,_,76,_,_,79,_],[83,_,_,79,_,_,_,_]],1),
 'kikker':(0,['C','Dm','G','C'],[[72,_,79,_,72,_,76,_],[74,_,81,_,_,77,_,_],[71,_,79,_,74,_,71,_],[72,_,76,_,84,_,_,_]],0),
 'quiz':(2,['C','Em','F','G'],[[76,_,72,_,76,79,_,_],[79,_,76,_,_,71,_,_],[77,_,81,_,_,77,_,_],[74,_,71,_,79,_,_,_]],0),
 'koor':(0,['C','F','G','C'],[[72,_,_,_,76,_,_,_],[77,_,_,_,72,_,_,_],[74,_,_,_,79,_,_,_],[76,_,_,_,72,_,_,_]],0),
 'dag':(0,['C','Am','Dm','G','C'],[[79,_,76,_,72,74,76,_],[81,_,76,_,72,_,69,_],[74,77,_,81,_,77,74,_],[79,_,_,74,71,_,74,_],[72,_,76,_,84,_,_,_]],0)}
t=0
for n,e in SEC: tr,ch,me,ca=MU[n]; T.section(t,e,tr,ch,me,calm=bool(ca)); t=e
d=np.ones(len(T.m))                       # muziek zachter tijdens luisteren en antwoorden
for a,b in QUIET: d[int(a*SR):int(b*SR)]=.4
w=4410*2+1; k=np.cumsum(np.concatenate([np.full(w,d[0]),d])); d=(k[w:]-k[:-w])/w; T.m*=d
T.save()
json.dump(dict(DUR=DUR,EV=EV,SEC=SEC,CUE=CUE,QZ=QZ),open('tijden.json','w'))
