import json, random, math, sys
ENV=json.load(open(sys.argv[1])); OUT=sys.argv[2]
random.seed(7)
N=96  # 8s @12fps
steps=[{"cmd":"layer.select","params":{"layer":1}},
       {"cmd":"timeline.goto","params":{"frame":0}},
       {"cmd":"draw.rect","params":{"x":-10,"y":-10,"w":560,"h":980,"fill":"#6b8f3a"}},
       {"cmd":"timeline.insert_frame","params":{"layer":1,"frame":N-1,"count":N-1}}]
# fala: quadros com boca mexendo (silabas)
def speaking(f): return f<len(ENV) and ENV[f]>0.06
def lvl(f): return ENV[f] if f<len(ENV) else 0
for f in range(N):
    j=lambda: random.uniform(-5,5)
    for lid in (2,3,4):
        steps.append({"cmd":"layer.select","params":{"layer":lid}})
        steps.append({"cmd":"timeline.goto","params":{"frame":f}})
        steps.append({"cmd":"timeline.insert_blank_keyframe","params":{"layer":lid,"frame":f}})
        if lid==2:
            bob=math.sin(f/3)*8
            d=(f"M{50+j()} {800+bob} C{40+j()} {560+bob} {190+j()} {470+bob} {300+j()} {500+bob} "
               f"C{430+j()} {540+bob} {500+j()} {680+bob} {480+j()} {800+bob} Z")
            steps.append({"cmd":"draw.path","params":{"d":d,"fill":"#c9a24a","stroke":"#000000","stroke_width":9}})
            # rastro de bava
            steps.append({"cmd":"draw.path","params":{"d":f"M30 {806+bob} L510 {806+bob} L500 {840+bob+j()} L40 {840+bob+j()} Z","fill":"#9be07a","stroke":"#000000","stroke_width":7}})
        if lid==3:
            bob=math.sin(f/3)*8
            for ex in (160,300):
                ey=520+bob+j()
                steps.append({"cmd":"draw.ellipse","params":{"x":ex,"y":ey,"w":120,"h":120,"fill":"#ffffff","stroke":"#000000","stroke_width":9}})
                px=ex+60+random.uniform(-26,26)-20; py=ey+60+random.uniform(-26,26)-20
                steps.append({"cmd":"draw.ellipse","params":{"x":px,"y":py,"w":40,"h":40,"fill":"#000000"}})
        if lid==4:
            bob=math.sin(f/3)*8
            e=lvl(f); o=6 if e<0.06 else (48 if e>0.45 else (30 if e>0.2 else 14))
            steps.append({"cmd":"draw.ellipse","params":{"x":230,"y":680+bob-o/2+j()/2,"w":90,"h":o+10,"fill":"#2b0a14","stroke":"#000000","stroke_width":6}})
            if o>=30:
                steps.append({"cmd":"draw.ellipse","params":{"x":250,"y":680+bob+o/2-6,"w":50,"h":16,"fill":"#ff6f91"}})
json.dump(steps,open(OUT,"w"))
print(len(steps))
