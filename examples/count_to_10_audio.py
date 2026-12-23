import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from ooki_audio import *
W=['One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten']
L=[(.6,"Hello, friends! I'm Ooki, the owl!",.95),(4.4,"Are you ready? Let's count together!",.95),(8.5,"Ooh, look! An apple tree! Let's count!",.95)]
AP=["One red apple!","Two red apples!","Three! Yay!","Four yummy apples!","Wow! Five apples!"]
DU=["Hello, little duck!","Two little ducks!","Three little ducks!","Four! Splish, splash!","Yay! Five little ducks!","Six little ducks!","Seven! Quack, quack!","Eight happy ducks!","Nine! Almost there!","Hooray! Ten ducks!"]
for i in range(5): L+=[(12.5+4*i,W[i]+'!',.85),(14+4*i,AP[i],.92),(32+i,W[i]+'!',1)]
L+=[(37.2,"Five red apples! Yummy!",1),(40.8,"Oh, look! Little ducks! Let's count them!",1)]
for i in range(10): L+=[(44.5+4*i,W[i]+'!',.85),(46+4*i,DU[i],.92)]
L+=[(84.4,"Ten little ducks!",.92),(86.6,"Quack! Quack! Quack!",.9),(89,"You did it! Yay!",.92),(92.7,"Wow! Balloons! What colors do you see?",1)]
CN=['red','blue','yellow','green','orange','purple']
Q=["What color is this?","Ooh! What color is this?","And what color is this?","Do you know this color?","Hmm! What color is this?","Last one! What color is this?"]
A=["Yes! It's a red balloon!","Good job! It's blue!","Yay! A yellow balloon!","Yes! Green, like a frog!","Wow! An orange balloon!","Hooray! It's purple!"]
for i,c in enumerate(CN): L+=[(96.8+7*i,Q[i],.92),(100.3+7*i,c.capitalize()+'!',.8),(101.6+7*i,A[i],.95)]
L+=[(138.4,"So many beautiful colors! I love them!",.95),(144.7,"Ooh, the moon is here! Let's count the stars!",.98)]
for i in range(10): L.append((148.4+3*i,W[i]+'!',.8))
L+=[(178.5,"Wow! Ten shiny stars!",.9),(181.5,"You counted all the way to ten!",.95),(187,"Great job, friends!",.92),(189.9,"Bye bye! See you next time!",.92)]
_=None
S=[ # eind, transpositie, akkoorden, melodieen
 (40,0,['C','G','Am','F'],[[72,_,76,79,_,76,74,72],[74,_,71,74,79,_,74,_],[76,_,72,76,81,_,79,76],[77,_,76,74,72,_,_,_]]),
 (92,5,['C','F','C','G','Am','F','G','C'],[[67,67,_,72,_,_,76,_],[77,_,76,_,72,_,69,_],[67,_,72,_,76,76,_,_],[74,_,_,71,_,67,_,_],[72,72,_,76,_,_,72,_],[69,_,72,_,77,_,_,_],[74,_,71,_,67,_,71,_],[72,_,_,_,67,_,72,_]]),
 (144,2,['C','Em','F','G','C','Am','Dm','G'],[[76,_,_,79,_,_,84,_],[83,_,79,_,76,_,_,_],[77,_,_,81,_,_,84,_],[83,_,79,_,74,_,_,_],[72,_,76,_,79,_,76,_],[81,_,_,79,_,76,_,_],[77,_,74,_,69,_,74,_],[74,_,79,_,_,_,_,_]]),
 (186,-3,['C','Am','F','G'],[[79,_,_,_,76,_,_,_],[72,_,_,_,76,_,_,_],[77,_,_,_,72,_,_,_],[74,_,_,_,71,_,_,_]]),
 (196,0,['C','G','F','C'],[[72,_,76,79,_,76,74,72],[74,_,71,74,79,_,74,_],[77,_,76,74,72,_,74,_],[72,_,_,_,84,_,_,_]])]
T=Track(196); assert T.speak(L)
t=0
for i,(e,tr,ch,me) in enumerate(S): T.section(t,e,tr,ch,me,calm=i==3); t=e
for i in range(5): T.pop(13+4*i); T.note(32+i,[84,86,88,91,96][i],.14,.35)
for i in range(10): T.pop(45.3+4*i); T.note(148.3+3*i,[72,74,76,79,81,84,86,88,91,93][i]-3,.2,.7)
for i in range(6):
    for q,p in enumerate((74,78,81)): T.note(100.2+7*i+q*.09,p+5,.12,.4)
T.save()
