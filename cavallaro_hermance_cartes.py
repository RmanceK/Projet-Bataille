### Projet Bataille

from random import *
from tkinter import *
from tkinter import messagebox

les_jeux = []
n = 0
termine = False
couleurs = ["pique", "coeur", "carreau", "trèfle"]
valeurs_cartes = ["As", "2", "3" ,"4", "5", "6", "7", "8", "9", "10", "V", "D", "R" ]
Joueurs = { 0 : 'Joueur1', 1 : 'Joueur2', 2 : 'Joueur3', 3 : 'Joueur4' }
ListeCarte = ['sk','c1','c2','c3','c4','c5','c6','c7','c8','c9','c10','cj','cq','ck'
              ,'h1','h2','h3','h4','h5','h6','h7','h8','h9','h10','hj','hq','hk'
              ,'d1','d2','d3','d4','d5','d6','d7','d8','d9','d10','dj','dq','dk'
              ,'s1','s2','s3','s4','s5','s6','s7','s8','s9','s10','sj','sq']

Carte_numero = {'s13' : 0,'c14' : 1,'c2' : 2,'c3' : 3,'c4' : 4,'c5' : 5,'c6' : 6,'c7' : 7,'c8' : 8,'c9' : 9,'c10' : 10,'c11' : 11,'c12' : 12,'c13' : 13
              ,'h14' : 14,'h2' : 15,'h3' : 16,'h4' : 17,'h5' : 18,'h6' : 19,'h7' : 20,'h8' : 21,'h9' : 22,'h10' : 23,'h11' : 24,'h12' : 25,'h13' : 26
              ,'d14' : 27,'d2' : 28,'d3' : 29,'d4' : 30,'d5' : 31,'d6' : 32,'d7' : 33,'d8' : 34,'d9' : 35,'d10' : 36,'d11' : 37,'d12' : 38,'d13' : 39
              ,'s14' : 40,'s2' : 41,'s3' : 42,'s4' : 43,'s5' : 44,'s6' : 45,'s7' : 46,'s8' : 47,'s9' : 48,'s10' : 49,'s11' : 50,'s12': 51}

dicouleur = {'carreau' : 'd', 'coeur' : 'h', 'pique' : 's', 'trèfle' : 'c'}
divaleur = {'As' : 14, '2' : 2, '3' : 3, '4' : 4, '5' : 5, '6' : 6, '7' : 7, '8' : 8, '9' : 9, '10' : 10, 'V' : 11, 'D' : 12, 'R' : 13}


def creer_jeu():
    jeu = []
    for i in couleurs:
        for j in valeurs_cartes:
            jeu.append((j,i))
    return jeu
    
def melange(jeu = creer_jeu()):
    shuffle(jeu)
    return jeu

def distribue(jeu = melange()):
    global les_jeux,n
    for i in range(n):
        joueur = jeu[(52//n)*i : (52//n)+(52//n)*i]
        les_jeux.append(joueur)
    return les_jeux


def jouer():
    global n, les_jeux, termine, liste_gagnant
    gagnant = 0
    i = 1
    while i < n:
        if divaleur[les_jeux[gagnant][0][0]] > divaleur[les_jeux[i][0][0]]:
            i += 1
        elif divaleur[les_jeux[gagnant][0][0]] < divaleur[les_jeux[i][0][0]]:
            gagnant = i
            i += 1
        elif divaleur[les_jeux[gagnant][0][0]] == divaleur[les_jeux[i][0][0]]:
            gagnant = n + 1
            i = n
    if gagnant < n + 1:
        for k in range(n):
            carte = les_jeux[k][0]
            del les_jeux[k][0]
            les_jeux[gagnant].append(carte)
    else:
        for k in range(n):
            carte = les_jeux[k][0]
            del les_jeux[k][0]
            les_jeux[k].append(carte)
    for j in range(n):
        if len(les_jeux[j]) == 0:       #Un des joueurs n'a plus de cartes            
            termine = True
            gagnant = 0
            liste_gagnant = []
            for o in range(1, n):
                if len(les_jeux[gagnant]) < len(les_jeux[o]):       #Trouve le gagnant
                    gagnant = o
                    liste_gagnant.clear()
                elif len(les_jeux[gagnant]) == len(les_jeux[o]):        #Cas de deux gagnants
                    liste_gagnant.append(o)
            liste_gagnant.append(gagnant)


def changeCarte1():
    global imageGif, can1, can2, maCarte1, maCarte2, Nbr_Cartes1, Nbr_Cartes2
    index = Carte_numero[dicouleur[les_jeux[0][0][1]] + str(divaleur[les_jeux[0][0][0]])]
    imageGif=PhotoImage(file='cards_gif/' + ListeCarte[index] + '.gif')
    can1.test=imageGif
    can1.itemconfigure(maCarte1,image=imageGif)
    Nbr_Cartes1.configure(text = 'Cartes : '+ str(len(les_jeux[0])))
    index = Carte_numero[dicouleur[les_jeux[1][0][1]] + str(divaleur[les_jeux[1][0][0]])]
    imageGif=PhotoImage(file='cards_gif/' + ListeCarte[index] + '.gif')
    can2.test=imageGif
    can2.itemconfigure(maCarte2,image=imageGif)
    Nbr_Cartes2.configure(text = 'Cartes : '+ str(len(les_jeux[1])))

def changeCarte2():
    global imageGif,can1,can2, can3, maCarte1, maCarte3, maCarte2
    index = Carte_numero[dicouleur[les_jeux[0][0][1]] + str(divaleur[les_jeux[0][0][0]])]
    imageGif=PhotoImage(file='cards_gif/' + ListeCarte[index] + '.gif')
    can1.test=imageGif
    can1.itemconfigure(maCarte1,image=imageGif)
    index = Carte_numero[dicouleur[les_jeux[1][0][1]] + str(divaleur[les_jeux[1][0][0]])]
    imageGif=PhotoImage(file='cards_gif/' + ListeCarte[index] + '.gif')
    can2.test=imageGif
    can2.itemconfigure(maCarte2,image=imageGif)
    index = Carte_numero[dicouleur[les_jeux[2][0][1]] + str(divaleur[les_jeux[2][0][0]])]
    imageGif=PhotoImage(file='cards_gif/' + ListeCarte[index] + '.gif')
    can3.test=imageGif
    can3.itemconfigure(maCarte3,image=imageGif)
    Nbr_Cartes1.configure(text = 'Cartes : '+ str(len(les_jeux[0])))
    Nbr_Cartes2.configure(text = 'Cartes : '+ str(len(les_jeux[1])))
    Nbr_Cartes3.configure(text = 'Cartes : '+ str(len(les_jeux[2])))

def changeCarte3():
    global imageGif,can1,can2, can3, maCarte1, maCarte3, maCarte2, can4, maCarte4, Nbr_Cartes4
    index = Carte_numero[dicouleur[les_jeux[0][0][1]] + str(divaleur[les_jeux[0][0][0]])]
    imageGif=PhotoImage(file='cards_gif/' + ListeCarte[index] + '.gif')
    can1.test=imageGif
    can1.itemconfigure(maCarte1,image=imageGif)
    index = Carte_numero[dicouleur[les_jeux[1][0][1]] + str(divaleur[les_jeux[1][0][0]])]
    imageGif=PhotoImage(file='cards_gif/' + ListeCarte[index] + '.gif')
    can2.test=imageGif
    can2.itemconfigure(maCarte2,image=imageGif)
    index = Carte_numero[dicouleur[les_jeux[2][0][1]] + str(divaleur[les_jeux[2][0][0]])]
    imageGif=PhotoImage(file='cards_gif/' + ListeCarte[index] + '.gif')
    can3.test=imageGif
    can3.itemconfigure(maCarte3,image=imageGif)
    index = Carte_numero[dicouleur[les_jeux[3][0][1]] + str(divaleur[les_jeux[3][0][0]])]
    can4.test=imageGif
    imageGif=PhotoImage(file='cards_gif/' + ListeCarte[index] + '.gif')
    can4.itemconfigure(maCarte4,image=imageGif)
    Nbr_Cartes1.configure(text = 'Cartes : '+ str(len(les_jeux[0])))
    Nbr_Cartes2.configure(text = 'Cartes : '+ str(len(les_jeux[1])))
    Nbr_Cartes3.configure(text = 'Cartes : '+ str(len(les_jeux[2])))
    Nbr_Cartes4.configure(text = 'Cartes : '+ str(len(les_jeux[3])))

def lancer1():
    if termine == False:
        jouer()
    if termine == False:
        changeCarte1()
    else:
        gagnant = [Joueurs[liste_gagnant[g]] for g in range(len(liste_gagnant))]
        gagnant_final = " ".join(gagnant)
        messagebox.showinfo("Gagnant", str(gagnant_final))
        return

def lancer2():
    if termine == False:
        jouer()
    if termine == False:
        changeCarte2()
    else:
        gagnant = [Joueurs[liste_gagnant[g]] for g in range(len(liste_gagnant))]
        gagnant_final = " ".join(gagnant)
        return

def lancer3():
    global liste_gagnant
    if termine == False:
        jouer()
    if termine == False:
        changeCarte3()
    else:
        gagnant = [Joueurs[liste_gagnant[g]] for g in range(len(liste_gagnant))]
        gagnant_final = " ".join(gagnant)
        messagebox.showinfo("Gagnant", str(gagnant_final))
        return

def suivant1():
    global n, can1, can2, maCarte1, maCarte2, Nbr_Cartes1, Nbr_Cartes2
    Initialisation.destroy()
    n = 2
    distribue()
    Plateau = Tk()
    Plateau.title('Plateau de jeu')
    Plateau.geometry("800x800")
    Plateau['bg']='darkgreen'
    Label1 = Label(Plateau, text = "Joueur 1")
    Label1.place(x=20, y=370)
    Label2 = Label(Plateau, text = "Joueur 2")
    Label2.place(x=730, y=370)
    BoutonL=Button(Plateau,text="Jouer !",command=lancer1)
    BoutonL.pack()
    BoutonL.place(x=400, y=400)
    Nbr_Cartes1 = Label(Plateau, text = 'Cartes : '+ str(len(les_jeux[0])))
    Nbr_Cartes1.pack()
    Nbr_Cartes1.place(x=95, y=440)
    can1 = Canvas(Plateau, width =65, height =90, bg ='white')
    can1.pack()
    can1.place(x=90, y=330)
    Nbr_Cartes2 = Label(Plateau, text = 'Cartes : '+ str(len(les_jeux[1])))
    Nbr_Cartes2.pack()
    Nbr_Cartes2.place(x=645, y=440)
    can2 = Canvas(Plateau, width =65, height =90, bg ='white')
    can2.pack()
    can2.place(x=640, y=330)
    btn=Button(Plateau,text="Quitter",command=Plateau.destroy)
    btn.pack()
    btn.place(x=380, y=650)
    index1=Carte_numero[dicouleur[les_jeux[0][0][1]] + str(divaleur[les_jeux[0][0][0]])]
    index2=Carte_numero[dicouleur[les_jeux[1][0][1]] + str(divaleur[les_jeux[1][0][0]])]
    imageGif1=PhotoImage(file='cards_gif/' + ListeCarte[index1] + '.gif')
    imageGif2=PhotoImage(file='cards_gif/' + ListeCarte[index2] + '.gif')
    maCarte1 = can1.create_image((0, 0), image =imageGif1, anchor="nw")
    maCarte2 = can2.create_image((0, 0), image =imageGif2, anchor="nw")
    Plateau.mainloop()
    return

def suivant2():
    global n,  can1, can2, can3, maCarte1, maCarte2, maCarte3, Nbr_Cartes1, Nbr_Cartes2, Nbr_Cartes3
    Initialisation.destroy()
    n = 3
    distribue()
    Plateau = Tk()
    Plateau.title('Plateau de jeu')
    Plateau.geometry("800x800")
    Plateau['bg']='darkgreen'
    Label1 = Label(Plateau, text = "Joueur 1")
    Label1.place(x=20, y=370)
    Label2 = Label(Plateau, text = "Joueur 2")
    Label2.place(x=730, y=370)
    Label3 = Label(Plateau, text = "Joueur 3")
    Label3.place(x=380, y=20)
    Nbr_Cartes1 = Label(Plateau, text = 'Cartes : '+ str(len(les_jeux[0])))
    Nbr_Cartes1.pack()
    Nbr_Cartes1.place(x=95, y=440)
    Nbr_Cartes2 = Label(Plateau, text = 'Cartes : '+ str(len(les_jeux[0])))
    Nbr_Cartes2.pack()
    Nbr_Cartes2.place(x=645, y=440)
    Nbr_Cartes3 = Label(Plateau, text = 'Cartes : '+ str(len(les_jeux[0])))
    Nbr_Cartes3.pack()
    Nbr_Cartes3.place(x=375, y=170)
    BoutonL=Button(Plateau,text="Jouer !",command=lancer2)
    BoutonL.pack()
    BoutonL.place(x=400, y=400)
    can1 = Canvas(Plateau, width =65, height =90, bg ='white')
    can1.pack()
    can1.place(x=90, y=330)
    can2 = Canvas(Plateau, width =65, height =90, bg ='white')
    can2.pack()
    can2.place(x=640, y=330)
    can3 = Canvas(Plateau, width =65, height =90, bg ='white')
    can3.pack()
    can3.place(x=370, y=60)
    btn=Button(Plateau,text="Quitter",command=Plateau.destroy)
    btn.pack()
    btn.place(x=380, y=650)
    index1=Carte_numero[dicouleur[les_jeux[0][0][1]] + str(divaleur[les_jeux[0][0][0]])]
    index2=Carte_numero[dicouleur[les_jeux[1][0][1]] + str(divaleur[les_jeux[1][0][0]])]
    index3=Carte_numero[dicouleur[les_jeux[2][0][1]] + str(divaleur[les_jeux[2][0][0]])]
    imageGif1=PhotoImage(file='cards_gif/' + ListeCarte[index1] + '.gif')
    imageGif2=PhotoImage(file='cards_gif/' + ListeCarte[index2] + '.gif')
    imageGif3=PhotoImage(file='cards_gif/' + ListeCarte[index3] + '.gif')
    maCarte1 = can1.create_image((0, 0), image =imageGif1, anchor="nw")
    maCarte2 = can2.create_image((0, 0), image =imageGif2, anchor="nw")
    maCarte3 = can3.create_image((0, 0), image =imageGif3, anchor="nw")
    Plateau.mainloop()
    jouer()
    return

def suivant3():
    global n,  can1, can2, can3, can4, maCarte1, maCarte2, maCarte3, maCarte4, Nbr_Cartes1, Nbr_Cartes2, Nbr_Cartes3, Nbr_Cartes4
    Initialisation.destroy()
    n = 4
    distribue()
    Plateau = Tk()
    Plateau.title('Plateau de jeu')
    Plateau.geometry("800x800")
    Plateau['bg']='darkgreen'
    Label1 = Label(Plateau, text = "Joueur 1")
    Label1.place(x=20, y=370)
    Label2 = Label(Plateau, text = "Joueur 2")
    Label2.place(x=730, y=370)
    Label3 = Label(Plateau, text = "Joueur 3")
    Label3.place(x=380, y=680)
    Label4 = Label(Plateau, text = "Joueur 4")
    Label4.place(x=380, y=20)
    Nbr_Cartes1 = Label(Plateau, text = 'Cartes : '+ str(len(les_jeux[0])))
    Nbr_Cartes1.pack()
    Nbr_Cartes1.place(x=95, y=440)
    Nbr_Cartes2 = Label(Plateau, text = 'Cartes : '+ str(len(les_jeux[0])))
    Nbr_Cartes2.pack()
    Nbr_Cartes2.place(x=645, y=440)
    Nbr_Cartes3 = Label(Plateau, text = 'Cartes : '+ str(len(les_jeux[0])))
    Nbr_Cartes3.pack()
    Nbr_Cartes3.place(x=375, y=530)
    Nbr_Cartes4 = Label(Plateau, text = 'Cartes : '+ str(len(les_jeux[0])))
    Nbr_Cartes4.pack()
    Nbr_Cartes4.place(x=375, y=170)
    BoutonL=Button(Plateau,text="Jouer !",command=lancer3)
    BoutonL.pack()
    BoutonL.place(x=400, y=400)
    can1 = Canvas(Plateau, width =65, height =90, bg ='white')
    can1.pack()
    can1.place(x=90, y=330)
    can2 = Canvas(Plateau, width =65, height =90, bg ='white')
    can2.pack()
    can2.place(x=640, y=330)
    can3 = Canvas(Plateau, width =65, height =90, bg ='white')
    can3.pack()
    can3.place(x=370, y=570)
    can4 = Canvas(Plateau, width =65, height =90, bg ='white')
    can4.pack()
    can4.place(x=370, y=60)
    btn=Button(Plateau,text="Quitter",command=Plateau.destroy)
    btn.pack()
    btn.place(x=380, y=370)
    index1=Carte_numero[dicouleur[les_jeux[0][0][1]] + str(divaleur[les_jeux[0][0][0]])]
    index2=Carte_numero[dicouleur[les_jeux[1][0][1]] + str(divaleur[les_jeux[1][0][0]])]
    index3=Carte_numero[dicouleur[les_jeux[2][0][1]] + str(divaleur[les_jeux[2][0][0]])]
    index4=Carte_numero[dicouleur[les_jeux[3][0][1]] + str(divaleur[les_jeux[3][0][0]])]
    imageGif1=PhotoImage(file='cards_gif/' + ListeCarte[index1] + '.gif')
    imageGif2=PhotoImage(file='cards_gif/' + ListeCarte[index2] + '.gif')
    imageGif3=PhotoImage(file='cards_gif/' + ListeCarte[index3] + '.gif')
    imageGif4=PhotoImage(file='cards_gif/' + ListeCarte[index4] + '.gif')
    maCarte1 = can1.create_image((0, 0), image =imageGif1, anchor="nw")
    maCarte2 = can2.create_image((0, 0), image =imageGif2, anchor="nw")
    maCarte3 = can3.create_image((0, 0), image =imageGif3, anchor="nw")
    maCarte4 = can4.create_image((0, 0), image =imageGif4, anchor="nw")
    Plateau.mainloop()
    return

########################################### Début de l'affichage #########################################################

Initialisation = Tk()
Initialisation.title('Initialisation')
Initialisation.geometry("200x200")
Initialisation['bg']='darkgreen'

Label1 = Label(Initialisation, text = 'Nombre de joueurs :')
Label1.place(x=50, y=10)

Bouton1 = Button(Initialisation, text = "2 joueurs", command = suivant1)
Bouton1.pack()
Bouton1.place(x=75, y=50)
Bouton2 = Button(Initialisation, text = "3 joueurs", command = suivant2)
Bouton2.pack()
Bouton2.place(x=75, y=100)
Bouton3 = Button(Initialisation, text = "4 joueurs", command = suivant3)
Bouton3.pack()
Bouton3.place(x=75, y=150)

Initialisation.mainloop()

###########################################################################################################################

