# Vormen met Ooki: cirkel, vierkant, driehoek, rechthoek, hart. Draai in werk/: python3 ../examples/shapes_audio.py
# Let op: "It's a heart" klinkt bij deze stem als een lelijk woord. Gebruik "The kite is a heart" of "This is a heart".
import sys,os,json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from ooki_audio import *
_=None
T=Track(320); now=0; SEC=[]; QUIET=[]; CUE={}; rng=np.random.default_rng(3)
def say_(txt,sp=.93,gap=.35):
    global now
    assert T.speak([(now,txt,sp)]); e=np.where(abs(T.voice)>.004)[0][-1]/SR; print(round(now,2),round(e,2),txt); now=e+gap
def wait(d):
    global now
    QUIET.append((now,now+d)); now+=d
def cue(n,d=0): CUE[n]=round(now+d,3)
def ding(t,tr=0):
    for q,p in enumerate((72,79,84,88)): T.note(t+q*.08,p+tr,.11,.4)
def end(name,extra=.4):
    global now
    now=2*np.ceil((now+extra)/2); SEC.append([name,float(now)]); now+=.8
def knock(t):
    for i in range(3):
        u=np.arange(int(.15*SR))/SR; T.sound(t+.28*i,np.sin(2*np.pi*190*u)*np.exp(-u/.03)*np.minimum(1,u/.003),.3)
def noise(d,w,per):   # zachte ruis (golven, wind)
    x=np.convolve(rng.normal(size=int(d*SR)),np.ones(w)/w,'same'); u=np.arange(len(x))/SR
    return x/abs(x).max()*(.55+.45*np.sin(2*np.pi*u/per))*np.minimum(1,u/.8)*np.minimum(1,(d-u)/.8)
def whistle(t,g=.16):
    for a,d in ((0,.35),(.5,.8)):
        u=np.arange(int(d*SR))/SR; T.sound(t+a,sum(np.sin(2*np.pi*f*u) for f in (440,554,659))*np.minimum(1,u/.05)*np.minimum(1,(d-u)/.12),g)
def count(name,words):
    for i,w in enumerate(words): cue(f'{name}{i}'); T.pop(now); say_(w,.88,.8)
ASK=2.9
# intro
now=.7; say_("Hello, friends! I'm Ooki, the owl!",.95); cue('titel'); say_("Today, let's learn shapes!",.95)
say_("Are you ready? Let's go and find them!",.95); end('intro')
# cirkel
say_("Look at the hill! Something is rolling down!",.95); cue('circle_in'); now+=1.9; say_("What shape is this?",.92); cue('circle_q'); wait(ASK)
cue('circle'); ding(now); say_("It's a circle! Hello, circle!"); say_("A circle is round. It has no corners!",.92)
say_("Can you draw a circle in the air? Round and round!",.93,.1); cue('circle_t'); wait(4.2)
say_("Great job!",.92); cue('circle_a'); T.pop(now); say_("A wheel is a circle!",.92); cue('circle_b'); T.pop(now); say_("And a cookie is a circle! Yum!",.93); end('circle')
# vierkant
say_("Now it is evening in the little town.",.93); say_("Look! A window is opening! Who is there?",.95); cue('square_in'); now+=.9; say_("What shape do you see?",.92); cue('square_q'); wait(ASK)
cue('square'); ding(now,3); say_("It's a square! Hello, square!"); say_("Let's count the sides!",.93); count('square_n',["One!","Two!","Three!","Four!"])
say_("Four sides, and they are all the same!",.93); cue('square_a'); T.pop(now); say_("This picture is a square!",.92); cue('square_b'); T.pop(now); say_("And this pillow is a square! So soft!",.93); end('square')
# driehoek
w0=now-.8; say_("Splish, splash! We are at the sea!",.95); say_("Here comes a little boat!",.95); cue('triangle_in'); now+=2.2; say_("What shape is the sail?",.92); cue('triangle_q'); wait(ASK)
cue('triangle'); ding(now,-2); say_("It's a triangle! Hello, triangle!"); say_("Count the sides with me!",.93); count('triangle_n',["One!","Two!","Three!"])
say_("Three sides, and three corners!",.93); cue('triangle_a'); T.pop(now); say_("A party hat looks like a triangle!",.92); cue('triangle_b'); T.pop(now); say_("And a slice of pizza looks like a triangle, too!",.93); end('triangle')
T.sound(w0,noise(now-.8-w0,60,5),.07)
# rechthoek
say_("Now we are in a room full of books!",.95); knock(now); now+=1.1; say_("Knock, knock! Who is behind the door?",.95); cue('rectangle_in'); now+=.9; say_("What shape is it?",.92); cue('rectangle_q'); wait(ASK)
cue('rectangle'); ding(now,1); say_("It's a rectangle! Hello, rectangle!"); cue('rectangle_n0'); T.pop(now); say_("It has two long sides,",.92,.4); cue('rectangle_n1'); T.pop(now); say_("and two short sides!",.92)
cue('rectangle_a'); T.pop(now); say_("A door is a rectangle!",.92); cue('rectangle_b'); T.pop(now); say_("And a book is a rectangle! I love books!",.93); end('rectangle')
# hart
w0=now-.8; say_("Whoosh! It's a windy day!",.95); say_("Look up! A kite is dancing in the sky!",.95); cue('heart_in'); now+=1.4; say_("What shape is the kite?",.92); cue('heart_q'); wait(ASK)
cue('heart'); ding(now,4); say_("The kite is a heart! Hello, heart!"); say_("Let's draw a heart together! Down, and up again!",.92,.1); cue('heart_t'); wait(4.2)
say_("Beautiful!",.9); cue('heart_a'); say_("A heart says, I love you!",.92); say_("Give yourself a big, warm hug!",.92); cue('hug'); now+=2; end('heart')
T.sound(w0,noise(now-.8-w0,140,4),.05)
# zoekspel
say_("You know so many shapes! Let's play a game!",.95); QZ=[]
for ask,ans,k,row in (("Where is the circle?","Yes! That's the circle!",'circle',['square','circle','heart']),("Where is the triangle?","Good job! That's the triangle!",'triangle',['triangle','rectangle','circle']),
    ("Can you find the heart?","Yay! There is the heart!",'heart',['square','triangle','heart']),("Where is the square?","Super! That's the square!",'square',['heart','square','triangle']),("Can you find the rectangle?","Hooray! There is the rectangle!",'rectangle',['rectangle','circle','square'])):
    a=round(now,3); T.pop(now); say_(ask,.92,.1); wait(3); b=round(now,3); ding(now,2); say_(ans,.95,.8); QZ.append([k,row,a,b,round(now-.15,3)])
end('quiz')
# trein
say_("Now let's build something with our shapes!",.95)
cue('b_rect'); T.pop(now+.6); say_("One long rectangle!",.92,.6); cue('b_square'); T.pop(now+.6); say_("One square on top!",.92,.6); cue('b_tri'); T.pop(now+.6); say_("One little triangle!",.92,.6)
say_("Now the wheels! Let's count the circles!",.93)
count('b_c',["One!","Two!","Three!"]); cue('b_heart'); T.pop(now+.6); say_("And one heart, for love!",.85,.5)
say_("What did we make?",.92); wait(ASK); cue('trein'); ding(now); say_("It's a train! All aboard!",.95,.3); cue('rijden'); whistle(now); now+=1.6
say_("Can you say, choo, choo?",.92); wait(3); say_("Choo, choo! Here we go!",.95); now+=3; end('trein')
say_("You did it! Great job, friends!",.92,.5); cue('dag'); say_("Bye bye! See you next time!",.92); now+=2.8; end('dag',0)
DUR=SEC[-1][1]; print('duur',DUR,SEC)
x=CUE['rijden']+1.6
while x<DUR-2:      # zacht getjoek van de trein
    T.sound(x,noise(.2,8,9)*0+rng.normal(size=int(.2*SR))*np.exp(-np.arange(int(.2*SR))/SR/.04),.035); x+=.5
T.dur=DUR;T.N=int(DUR*SR);T.voice=T.voice[:T.N]
MU={ # transpositie, akkoorden, eigen melodie, rustig
 'intro':(2,['C','F','Am','G'],[[67,_,72,74,76,_,72,_],[77,76,_,72,69,_,_,_],[72,_,76,_,81,79,76,_],[74,_,79,_,71,_,67,_]],0),
 'circle':(0,['F','C','G','C','F','Am','G','C'],[[72,_,77,_,81,_,77,_],[79,_,76,_,72,_,_,_],[74,_,71,_,74,_,79,_],[76,_,_,_,72,_,_,_],[69,_,72,_,77,_,81,_],[84,_,81,_,76,_,_,_],[79,_,77,_,74,_,71,_],[72,_,_,_,_,_,_,_]],0),
 'square':(-3,['Am','Em','F','G'],[[81,_,_,_,76,_,72,_],[79,_,_,_,71,_,_,_],[77,_,_,_,72,_,69,_],[74,_,_,_,79,_,_,_]],1),
 'triangle':(4,['C','Dm','F','G'],[[72,_,_,76,_,_,79,_],[81,_,_,77,_,_,74,_],[77,_,_,81,_,_,72,_],[79,_,_,74,_,_,71,_]],0),
 'rectangle':(-5,['C','G','Dm','Am','F','C','G','C'],[[84,_,79,_,_,76,_,_],[83,_,79,_,_,74,_,_],[81,_,77,_,_,74,_,_],[76,_,72,_,_,_,81,_],[77,_,81,_,_,84,_,_],[79,_,76,_,_,72,_,_],[74,_,_,79,_,83,_,_],[84,_,_,_,_,_,_,_]],0),
 'heart':(1,['F','G','Em','Am'],[[81,_,_,77,_,_,_,_],[79,_,_,83,_,_,_,_],[79,_,_,76,_,_,71,_],[72,_,_,76,_,_,_,_]],1),
 'quiz':(3,['C','Am','F','G'],[[72,_,72,79,_,76,_,_],[76,_,76,81,_,72,_,_],[77,_,77,72,_,69,_,_],[74,_,74,79,_,71,_,_]],0),
 'trein':(-1,['C','C','F','G'],[[72,72,_,76,79,_,76,_],[84,_,79,_,76,_,72,_],[77,77,_,81,84,_,81,_],[79,_,74,_,71,74,79,_]],0),
 'dag':(-1,['C','F','G','C'],[[79,_,84,_,79,76,72,_],[81,_,77,_,72,_,77,_],[79,_,83,_,79,74,71,_],[72,_,76,79,84,_,_,_]],0)}
t=0
for n,e in SEC: tr,ch,me,ca=MU[n]; T.section(t,e,tr,ch,me,calm=bool(ca)); t=e
d=np.ones(len(T.m))
for a,b in QUIET: d[int(a*SR):int(b*SR)]=.45
w=4410*2+1; k=np.cumsum(np.concatenate([np.full(w,d[0]),d])); d=(k[w:]-k[:-w])/w; T.m*=d
T.save()
json.dump(dict(DUR=DUR,SEC=SEC,CUE=CUE,QZ=QZ),open('tijden.json','w'))
