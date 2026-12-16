import pygame
from Constante import TAILLE_CELLUE,TAILLE_TABLEAU, dico_ligne, dico_colonne, dico_piece

def damier(screen):
    for i in range(TAILLE_TABLEAU):
        for j in range(TAILLE_TABLEAU):
            if (i+j) % 2 != 0:
                pygame.draw.rect(screen,(0,0,0),(i*TAILLE_CELLUE,j*TAILLE_CELLUE,TAILLE_CELLUE,TAILLE_CELLUE))
            else :
                pygame.draw.rect(screen, (255,255,255),(i * TAILLE_CELLUE, j * TAILLE_CELLUE, TAILLE_CELLUE, TAILLE_CELLUE))

def init_plateau():
    ordre_piece=["tour","cavalier","fou","dame","roi","fou","cavalier","tour"]
    piece_noir=[]
    piece_blanc=[]
    pion_noir = ["pion_noir"] * 8
    pion_blanc = ["pion_blanc"] * 8

    for piece in ordre_piece:
        piece_noir.append(piece+"_noir")

    for piece in ordre_piece:
        piece_blanc.append(piece+"_blanc")

    plateau=[piece_noir,
             pion_noir,
             [None] * 8,
             [None] * 8,
             [None] * 8,
             [None] * 8,
             pion_blanc,
             piece_blanc
             ]
    return plateau

def test_pat():
    plateau = [[None] * 8 for _ in range(8)]
    plateau[0][0] = "roi_noir"
    plateau[3][2] = "dame_blanc"
    plateau[2][1] = "roi_blanc"
    return plateau

def dessiner_piece(plateau,screen,assets,retourne):

    for ligne in range(TAILLE_TABLEAU):
        for collone in range(TAILLE_TABLEAU):
            if plateau[ligne][collone]!= None :
                screen.blit(assets[plateau[ligne][collone]], case_to_pixel(ligne, collone, retourne))

def notation_case(case):
    ligne, colonne = case
    notation_ligne=dico_ligne[ligne]
    notation_colonne=dico_colonne[colonne]
    notation=notation_colonne+notation_ligne
    return notation
def notation_coup(coup):
    piece_deplacer,case_depart,piece_presente_case_arriver,case_arriver,type_coup,promotion=coup
    type_piece=piece_deplacer.split("_")
    notation_piece=dico_piece[type_piece[0]]
    if piece_presente_case_arriver==None:
        resultat=notation_piece+notation_case(case_arriver)
    if piece_presente_case_arriver!=None:

        resultat=notation_piece+"x"+notation_case(case_arriver)
    if type_piece[0]=="pion" and piece_presente_case_arriver!=None:
        colonne_pion=dico_colonne[case_depart[1]]
        resultat=colonne_pion+"x"+notation_case(case_arriver)
    if type_piece[0]=="pion" and type_coup=="en_passant":
        colonne_pion = dico_colonne[case_depart[1]]
        resultat = colonne_pion + "x" + notation_case(case_arriver)
    if type_coup=="petit":
        resultat="O-O"
    elif type_coup=="grand":
        resultat="O-O-O"
    if promotion!=None:
        promotion=promotion.split("_")
        piece_promu=dico_piece[promotion[0]]
        resultat+="="+piece_promu
    return resultat

def dessiner_coordonnees(screen, police,retourne):
    derniere = TAILLE_TABLEAU - 1
    for i in range(TAILLE_TABLEAU):
        indice=i
        if retourne:
            indice=TAILLE_TABLEAU - 1 - i
        couleur = (255, 255, 255) if (i + derniere) % 2 != 0 else (0, 0, 0)
        lettre = police.render(dico_colonne[indice], True, couleur)
        x = (i + 1) * TAILLE_CELLUE - lettre.get_width() - 2
        y = (derniere + 1) * TAILLE_CELLUE - lettre.get_height() - 2
        screen.blit(lettre, (x, y))


        couleur = (255, 255, 255) if i % 2 != 0 else (0, 0, 0)
        chiffre = police.render(dico_ligne[indice], True, couleur)
        screen.blit(chiffre, (2, i * TAILLE_CELLUE + 2))

def pixel_to_case(x,y,retourne):
    ligne = y // TAILLE_CELLUE
    colonne = x // TAILLE_CELLUE
    if retourne:
        ligne = TAILLE_TABLEAU - 1 - ligne
        colonne = TAILLE_TABLEAU - 1 - colonne
    return ligne, colonne

def case_to_pixel(ligne,colonne,retourne):
    if retourne:
        ligne = TAILLE_TABLEAU - 1 - ligne
        colonne = TAILLE_TABLEAU - 1 - colonne
    x = colonne * TAILLE_CELLUE
    y = ligne * TAILLE_CELLUE
    return x, y


