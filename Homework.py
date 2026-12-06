import pgzrun
import random
HEIGHT=800
WIDTH=600

gamewon=False
gameover=False
level=1
list1=[]
yes=["tree.png"]
no=["axe.png"]

def create_objects():


    m=1
    for i in yes:
        temp=Actor(i)
        distance=WIDTH/(level+2)
        temp.x=distance*m 
        list1.append(temp)
        m+=1

def draw():
    screen.fill("cyan")
    for i in list1:
        i.draw()

def update():
    for i in list1:
        i.y=i.y+3
    if len(list1)==0:
        create_objects()
def on_mouse_down(pos):
    global gamewon,gameover,level,list1
    for i in list1:
        i.collidepoint(pos)
        if i.image=="tree.png":
            if level==3:
                 gamewon=True
            else:
                level+=1
                list1=[]
        else:
            gameover=True
                




pgzrun.go()