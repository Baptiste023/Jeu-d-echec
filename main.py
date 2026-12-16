import copy

import pygame
import json
from Plateau import damier,init_plateau, dessiner_piece,notation_coup,test_pat, dessiner_coordonnees,case_to_pixel,pixel_to_case
from Constante import TAILLE_CELLUE, TAILLE_TABLEAU,TAILLE_TABLEAU_NOTATION_COUP,HAUTEUR_LIGNE,NOMBRE_LIGNE_VISIBLE_PANNEAU_COUP, MARGE
from Assets import charger_assets
from Regles import regle_capture_et_case_vide, regle_promotion, REGLES, roi_en_echec, coup_roi_en_echec,a_un_coup_legal, regle_roque_complet, suffixe_coup,liste_materiel, repetition

pygame.init()
screen = pygame.display.set_mode((TAILLE_TABLEAU*TAILLE_CELLUE+TAILLE_TABLEAU_NOTATION_COUP, TAILLE_TABLEAU*TAILLE_CELLUE))
pygame.display.set_caption('Jeu d échecs')
assets=charger_assets()
plateau=init_plateau()

#print(plateau)
#print(regle_capture_et_case_vide(plateau,(7,0),(6,0))) # test capture de piece de meme couleur
#print(regle_capture_et_case_vide(plateau,(4,4),(3,3))) # test si la case vide
#print(regle_capture_et_case_vide(plateau,(6,0),(4,0))) # test si  deplacement valide
#print(notation_case((0,0)))# test de la fonction de conversion des coo des cases en notation officiel des case
#print(notation_case((7,7)))
#print(notation_coup(("cavalier_blanc", (7, 6), None, (5, 5), None, None)))# test de natation officel des coup
#print(notation_coup(("pion_blanc", (6, 4), None, (4, 4), None, None)))
#print(notation_coup(("pion_blanc", (4, 4), "pion_noir", (3, 3), None, None)))# test notation prise
#print(notation_coup(("pion_blanc", (3, 4), None, (2, 3), "en_passant", None)))# test notation prise en passant
#print(notation_coup(("roi_blanc", (7, 4), None, (7, 6), "petit", None)))# test notation petit roque
#print(notation_coup(("roi_blanc", (7, 4), None, (7, 2), "grand", None)))# test notation grand roque
#print(notation_coup(("pion_blanc", (1, 4), None, (0, 4), None, "dame_blanc")))# test notation promation dame
#print(notation_coup(("pion_blanc", (1, 4), "tour_noir", (0, 3), None, "dame_blanc")))# # test notation promation dame avec prise
#print(liste_materiel(init_plateau()))# test la liste de matériel present au début
#print(case_to_pixel(0, 0, False))  # (0, 0)
#print(case_to_pixel(7, 3, False))  # (150, 350)
#print(case_to_pixel(0, 0, True))   # (350, 350)
#print(case_to_pixel(7, 3, True))   # (200, 0)
print(pixel_to_case(0, 0, False))
print(pixel_to_case(160, 360, False))
print(pixel_to_case(360, 360, True))
print(pixel_to_case(210, 10, True))

TOUCHE_promotion={pygame.K_d:"dame",pygame.K_t:"tour",pygame.K_c:"cavalier",pygame.K_f:"fou"}


deplace = {"roi_blanc": False, "roi_noir": False,
           "tour_blanc_gauche": False, "tour_blanc_droite": False,
           "tour_noir_gauche": False, "tour_noir_droite": False}
CASE_ROOK = {(7, 4): "roi_blanc", (7, 0): "tour_blanc_gauche", (7, 7): "tour_blanc_droite",
             (0, 4): "roi_noir", (0, 0): "tour_noir_gauche", (0, 7): "tour_noir_droite"}

police=pygame.font.SysFont("Arial",20)
police_menu=pygame.font.SysFont("Arial",45)
police_plateau=pygame.font.SysFont("Arial",11)

Tour="blanc"
defilement=0
decompte_50_coup=0
etat=[]
historique=[]
notation=[]
position={}
position[repetition(plateau, Tour)] = 1
ecran="menu"
retourne=True
cible_en_passant = None
fin_de_partie = None
conetnu_case_cliquer=None
case_clique=None
case_promotion=None
running = True

damier(screen)
dessiner_piece(plateau,screen,assets,retourne)

pygame.display.flip()

def fin_de_tour(plateau,historique,Tour,decompte_50_coup,position):
    fin_de_partie = None
    if Tour == "blanc":
        Tour = "noir"
    else:
        Tour = "blanc"

    cle_position = repetition(plateau, Tour)
    position[cle_position] = position.get(cle_position, 0) + 1
    print("occurrences :", position[cle_position])

    #print("nb coup :",decompte_50_coup)
    if liste_materiel(plateau):
        fin_de_partie="Matériel insufissant"

    elif not a_un_coup_legal(plateau, Tour):
        if roi_en_echec(plateau, Tour):
            fin_de_partie = "Echèc et mat"
        else:
            fin_de_partie = "Pat"
    elif decompte_50_coup>=100:
        fin_de_partie="Règle des 50 coups"
    elif position[cle_position]==3:
        fin_de_partie = "Nulle par répétion"
    dernier_coup=notation_coup(historique[-1]) + suffixe_coup(plateau, Tour)
    notation.append(dernier_coup)
    conetnu_case_cliquer, case_clique, contenu_case_arriver, case_arriver, type_coup, promotion=historique[-1]
    print(dernier_coup)
    print(notation)
    if conetnu_case_cliquer.split("_")[0]=="pion" or contenu_case_arriver!= None:
        decompte_50_coup=0
    else:
        decompte_50_coup+=1
    print(fin_de_partie)
    return Tour, fin_de_partie, dernier_coup, decompte_50_coup

def nouvelle_partie():
    global plateau, Tour, defilement, decompte_50_coup, historique, notation
    global position, cible_en_passant, fin_de_partie, case_clique, case_promotion, deplace, etat

    plateau = init_plateau()
    Tour = "blanc"
    defilement = 0
    decompte_50_coup = 0
    historique = []
    notation = []
    position = {repetition(plateau, Tour): 1}
    cible_en_passant = None
    fin_de_partie = None
    case_clique = None
    case_promotion = None
    deplace = {"roi_blanc": False, "roi_noir": False,
               "tour_blanc_gauche": False, "tour_blanc_droite": False,
               "tour_noir_gauche": False, "tour_noir_droite": False}
    etat=[]

def sauvegarder_partie(plateau, Tour, historique, notation, deplace, decompte_50_coup, cible_en_passant, fin_de_partie, position):

    dico_sauvegarde_partie={}

    dico_sauvegarde_partie["Tour"] = Tour
    dico_sauvegarde_partie["plateau"] = plateau
    dico_sauvegarde_partie["notation"] = notation
    dico_sauvegarde_partie["regle_50_coup"] = decompte_50_coup
    dico_sauvegarde_partie["deplace"] = deplace
    dico_sauvegarde_partie["en_passant"] = cible_en_passant
    dico_sauvegarde_partie["fin_de_partie"] = fin_de_partie
    dico_sauvegarde_partie["historique"] = historique

    open("sauvegard.json", "w").write(json.dumps(dico_sauvegarde_partie))

    return dico_sauvegarde_partie

def charger_partie():
    try:
        with open("sauvegard.json", "r") as f:
            dico_chargement_partie = json.load(f)
    except FileNotFoundError:
        return False

    return dico_chargement_partie

def charger_et_appliquer_sauvegarde():

    global plateau, Tour, defilement, decompte_50_coup, notation,deplace,cible_en_passant,fin_de_partie,position,historique,case_promotion,case_clique, etat

    donnees = charger_partie()
    if donnees == False:
        return False
    plateau = donnees["plateau"]
    Tour = donnees["Tour"]
    notation = donnees["notation"]
    decompte_50_coup = donnees["regle_50_coup"]
    deplace = donnees["deplace"]
    if donnees["en_passant"] != None:
        cible_en_passant = tuple(donnees["en_passant"])
    else:
        cible_en_passant = None
    fin_de_partie = donnees["fin_de_partie"]
    position = {repetition(plateau, Tour): 1}
    nouvel_historique = []
    for piece, depart, capture, arrivee, type_coup, promotion in donnees["historique"]:
        nouvel_historique.append((piece, tuple(depart), capture, tuple(arrivee), type_coup, promotion))
    historique = nouvel_historique

    case_promotion = None
    case_clique = None
    defilement = 0
    etat=[]

    return True

while running:

    if ecran=="menu":
        screen.fill((0, 0, 0))
        text_1 = "Commencer partie"
        text_2 = "Problemes"
        text_3 = "Quitter"
        text_4= "Reprendre partie"
        text_5= "Charger partie"

        surface_1 = police_menu.render(text_1, True, (255, 255, 255))
        surface_2 = police_menu.render(text_2, True, (255, 255, 255))
        surface_3 = police_menu.render(text_3, True, (255, 255, 255))
        surface_4 = police_menu.render(text_4, True, (255, 255, 255))
        surface_5 = police_menu.render(text_5, True, (255, 255, 255))

        rect_1 = surface_1.get_rect(center=(screen.get_width() / 2, screen.get_height() / 5))
        rect_2 = surface_2.get_rect(center=(screen.get_width() / 2, screen.get_height() * 3 / 6))
        rect_3 = surface_3.get_rect(center=(screen.get_width() / 2, screen.get_height() * 5 / 6))
        rect_4 = surface_4.get_rect(center=(screen.get_width() / 2, screen.get_height() * 2 / 6))
        rect_5 = surface_5.get_rect(center=(screen.get_width() / 2, screen.get_height() * 4 / 6))

        screen.blit(surface_1, rect_1)
        screen.blit(surface_2, rect_2)
        screen.blit(surface_3, rect_3)
        screen.blit(surface_4, rect_4)
        screen.blit(surface_5, rect_5)

        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button==1:
                x,y = event.pos
                print(x,y)

                if rect_1.collidepoint(event.pos):
                    nouvelle_partie()
                    ecran="partie"
                elif rect_2.collidepoint(event.pos):
                    ecran="probleme"
                elif rect_3.collidepoint(event.pos):
                    running=False
                elif rect_4.collidepoint(event.pos):
                    ecran="partie"
                elif rect_5.collidepoint(event.pos):
                    if charger_et_appliquer_sauvegarde():
                        ecran="partie"
                else:
                    continue

        continue


    if ecran=="probleme":
        screen.fill((0, 0, 0))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    ecran = "menu"
            if event.type == pygame.QUIT:
                running = False

        continue

    if ecran=="partie":

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEWHEEL:
                defilement += event.y
                ligne_jouer=(len(notation)+1)//2
                ligne_cacher=ligne_jouer-NOMBRE_LIGNE_VISIBLE_PANNEAU_COUP
                defilement=max(0,min(defilement,ligne_cacher))
                print(defilement)
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                x,y=event.pos
                if x >= TAILLE_CELLUE * TAILLE_TABLEAU:
                    continue
                ligne, collone=pixel_to_case(x,y,retourne)
                if case_promotion==None:
                    if fin_de_partie==None:
                        if case_clique==None:
                            if not plateau[ligne][collone]==None  and plateau[ligne][collone].split("_")[1] == Tour:
                                case_clique = (ligne, collone)
                                conetnu_case_cliquer=plateau[ligne][collone]
                                print("contenu : ", conetnu_case_cliquer) # test quelle piece est dans la case cliquer
                                print("case depart : ", case_clique) # test case de départ de la piece

                        else:
                            case_arriver=(ligne, collone)
                            contenu_case_arriver=plateau[case_arriver[0]][case_arriver[1]]
                            print("case arriver : ", case_arriver) # test case d'arrivé de la piece

                            type_piece = plateau[case_clique[0]][case_clique[1]].split("_")[0]
                            regle_piece = REGLES.get(type_piece)

                            roque = None
                            if type_piece == "roi" and case_clique[1] == 4 and case_arriver[0] == case_clique[0] and case_arriver[1] in (2, 6):
                                cote = "petit" if case_arriver[1] == 6 else "grand"
                                if regle_roque_complet(plateau, Tour, cote, deplace):
                                    roque = cote

                            direction = -1 if Tour == "blanc" else 1
                            en_passant = (type_piece == "pion" and case_arriver == cible_en_passant
                                          and case_arriver[0] - case_clique[0] == direction
                                          and abs(case_arriver[1] - case_clique[1]) == 1
                                          and not coup_roi_en_echec(plateau, Tour, case_clique, case_arriver))


                            coup_normal = (regle_capture_et_case_vide(plateau, case_clique, case_arriver) and regle_piece is not None and regle_piece(plateau, case_clique, case_arriver) and not coup_roi_en_echec(plateau, Tour, case_clique, case_arriver))

                            if coup_normal or roque is not None or en_passant:

                                etat.append((copy.deepcopy(plateau),Tour,copy.deepcopy(deplace),cible_en_passant,decompte_50_coup))
                                print(len(etat))

                                if case_clique in CASE_ROOK:
                                    deplace[CASE_ROOK[case_clique]] = True
                                if case_arriver in CASE_ROOK:
                                    deplace[CASE_ROOK[case_arriver]] = True

                                promotion = regle_promotion(plateau, case_clique, case_arriver)
                                if promotion:
                                    print("La promotion est activé : ",promotion) # test detection pion sur case de promotion
                                    case_promotion=case_arriver
                                    print("case promotion : ", case_promotion) # test case promotion
                                plateau[ligne][collone] = plateau[case_clique[0]][case_clique[1]]
                                plateau[case_clique[0]][case_clique[1]] = None


                                if roque is not None:
                                    l = case_arriver[0]
                                    if roque == "petit":
                                        plateau[l][5] = plateau[l][7]
                                        plateau[l][7] = None
                                    else:
                                        plateau[l][3] = plateau[l][0]
                                        plateau[l][0] = None


                                if en_passant:
                                    plateau[case_clique[0]][collone] = None


                                cible_en_passant = None
                                if type_piece == "pion" and abs(case_arriver[0] - case_clique[0]) == 2:
                                    cible_en_passant = ((case_arriver[0] + case_clique[0]) // 2, collone)


                                if roque is not None:
                                    type_coup = roque
                                elif en_passant:
                                    type_coup = "en_passant"
                                else:
                                    type_coup = None
                                # historique.append(("piece deplacer : ",conetnu_case_cliquer,"case de depart : ",case_clique,"piece presente dans la case d'arriver : ",contenu_case_arriver,"case d'arriver",case_arriver))
                                historique.append((conetnu_case_cliquer, case_clique, contenu_case_arriver, case_arriver, type_coup,None))
                                #print(historique)# historique complet de la partie
                                #print(historique[-1])# dernier coup de l'historique
                                if not promotion:
                                    Tour, fin_de_partie,dernier_coup, decompte_50_coup = fin_de_tour(plateau, historique, Tour,decompte_50_coup,position)
                                #print("blanc : ",a_un_coup_legal(plateau, "blanc")) # test si coup légal dispo pour blanc
                                #print("noir : ",a_un_coup_legal(plateau, "noir")) # test si coup légal dispo pour noir
                                #print("le roi blanc est en echec :",roi_en_echec(plateau, "blanc")) # test si le roi blanc est en échec
                                #print("le roi noir est en echec :", roi_en_echec(plateau, "noir"))  # test si le roi noir est en échec
                            case_clique = None

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:

                    if etat and case_promotion==None:
                        dernier_etat=etat.pop()
                        cle = repetition(plateau, Tour)
                        position[cle] -= 1
                        plateau=dernier_etat[0]
                        Tour=dernier_etat[1]
                        deplace=dernier_etat[2]
                        cible_en_passant=dernier_etat[3]
                        decompte_50_coup=dernier_etat[4]
                        case_clique=None
                        historique.pop()
                        notation.pop()
                        fin_de_partie=None

                if event.key == pygame.K_s:
                    if case_promotion == None : 
                        sauvegarde=sauvegarder_partie(plateau, Tour, historique, notation, deplace, decompte_50_coup, cible_en_passant, fin_de_partie, position)
                        print(sauvegarde)
                if event.key == pygame.K_l:
                    charger_et_appliquer_sauvegarde()
                if event.key == pygame.K_ESCAPE:
                    ecran="menu"
                if event.key == pygame.K_r:
                    retourne=not retourne
                if case_promotion != None:
                    ligne, colonne = case_promotion
                    pion = plateau[ligne][colonne]
                    couleur_promotion = pion.split("_")[1]
                    piece_promotion = TOUCHE_promotion.get(event.key)
                    if piece_promotion is not None:
                        plateau[ligne][colonne] = piece_promotion + "_" + couleur_promotion
                        historique[-1]=(*historique[-1][:5], plateau[ligne][colonne])
                        Tour, fin_de_partie,dernier_coup, decompte_50_coup = fin_de_tour(plateau, historique, Tour,decompte_50_coup,position)
                        case_promotion = None


        damier(screen)
        if case_clique != None:
            x,y=case_to_pixel(case_clique[0], case_clique[1], retourne)
            pygame.draw.rect(screen,(125,125,125),(x,y,TAILLE_CELLUE,TAILLE_CELLUE))
        dessiner_piece(plateau, screen, assets,retourne)
        dessiner_coordonnees(screen, police_plateau,retourne)

        nombre_ligne = (len(notation) + 1) // 2
        decalage = max(0, nombre_ligne - NOMBRE_LIGNE_VISIBLE_PANNEAU_COUP)
        if nombre_ligne > NOMBRE_LIGNE_VISIBLE_PANNEAU_COUP:
            decalage = nombre_ligne - NOMBRE_LIGNE_VISIBLE_PANNEAU_COUP

        pygame.draw.rect(screen, (0, 0, 0),
                         (TAILLE_CELLUE * TAILLE_TABLEAU, 0, TAILLE_TABLEAU_NOTATION_COUP, TAILLE_CELLUE * TAILLE_TABLEAU))

        for i, coup in enumerate(notation):
            ligne = i // 2 - decalage + defilement
            if ligne < 0 or ligne >= NOMBRE_LIGNE_VISIBLE_PANNEAU_COUP:
                continue
            y = ligne * HAUTEUR_LIGNE
            nombre_coup = str(i // 2 + 1) + "."
            x_nombre_coup = TAILLE_CELLUE * TAILLE_TABLEAU + 15
            if i % 2 == 0:
                x = TAILLE_CELLUE * TAILLE_TABLEAU + 50
                text_nb_coup = police.render(nombre_coup, True, (255, 255, 255))
                screen.blit(text_nb_coup, (x_nombre_coup, y))
            else:
                x = TAILLE_CELLUE * TAILLE_TABLEAU + 130

            text = police.render(coup, True, (255, 255, 255))
            screen.blit(text, (x, y))
            screen.blit(text, (x, y))
        if fin_de_partie != None:
            x_fin = TAILLE_CELLUE * TAILLE_TABLEAU + 10
            y_fin = TAILLE_CELLUE * TAILLE_TABLEAU - 3 * HAUTEUR_LIGNE

            text_fin_de_partie = police.render(fin_de_partie, True, (255, 255, 255))
            screen.blit(text_fin_de_partie, (x_fin, y_fin))

            if fin_de_partie == "Echèc et mat":
                couleur_adverse = "noir" if Tour == "blanc" else "blanc"
                texte = "Les " + couleur_adverse + " gagnent"
            else:
                texte = "Match nul"

            resultat = police.render(texte, True, (255, 255, 255))
            screen.blit(resultat, (x_fin, y_fin + HAUTEUR_LIGNE))

        pygame.display.flip()