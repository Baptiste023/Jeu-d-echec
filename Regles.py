from Constante import TAILLE_TABLEAU
import copy




def regle_capture_et_case_vide(plateau,case_depart,case_arrive):

    ligne_depart,colonne_depart=case_depart
    ligne_arrive,colonne_arrive=case_arrive

    if plateau[ligne_depart][colonne_depart]==None:
       return False

    piece_et_couleur_selectionner=plateau[ligne_depart][colonne_depart]
    piece_et_couleur_arriver = plateau[ligne_arrive][colonne_arrive]

    piece_selectionner, couleur_piece_selectionner = piece_et_couleur_selectionner.split("_")

    if piece_et_couleur_arriver != None:
        piece_presente_a_l_arrive, couleur_presente_a_l_arrive= piece_et_couleur_arriver.split("_")

        if couleur_presente_a_l_arrive == couleur_piece_selectionner:
            return False

    return True

def regle_pion(plateau,case_depart,case_arrive):
    ligne_depart,colonne_depart=case_depart
    ligne_arrive,colonne_arrive=case_arrive
    piece_et_couleur__selectionner = plateau[ligne_depart][colonne_depart]
    piece_selectionner, couleur_piece_selectionner = piece_et_couleur__selectionner.split("_")

    if couleur_piece_selectionner=="blanc":
        direction=1
        case_init=6
    else:
        direction=-1
        case_init=1

    if piece_selectionner=="pion":
        if ligne_depart - ligne_arrive == direction  and colonne_depart == colonne_arrive and plateau[ligne_arrive][colonne_arrive]==None:
            return True
        if ligne_depart - ligne_arrive == 2*direction  and colonne_depart == colonne_arrive and plateau[ligne_arrive][colonne_arrive]==None and ligne_depart == case_init and plateau[ligne_depart-direction][colonne_depart]==None:
            return True

        if ligne_depart - ligne_arrive == direction and abs(colonne_depart - colonne_arrive) == 1 and plateau[ligne_arrive][colonne_arrive] != None:
            return True
    else:
        return False

    return False

def regle_tour(plateau,case_depart,case_arrive):
    ligne_depart,colonne_depart=case_depart
    ligne_arrive,colonne_arrive=case_arrive

    if plateau[ligne_depart][colonne_depart]==None:
        return False

    if ligne_depart != ligne_arrive and colonne_depart == colonne_arrive :
        for i in range(min(ligne_depart,ligne_arrive)+1,max(ligne_depart,ligne_arrive)):
            if plateau[i][colonne_depart]!=None:
                return False
        return True

    if ligne_depart == ligne_arrive and colonne_depart != colonne_arrive :
        for i in range(min(colonne_depart,colonne_arrive)+1,max(colonne_depart,colonne_arrive)):
            if plateau[ligne_depart][i]!=None:
                return False
        return True

    return False

def regle_fou(plateau,case_depart,case_arrive):
    ligne_depart,colonne_depart=case_depart
    ligne_arrive,colonne_arrive=case_arrive

    if plateau[ligne_depart][colonne_depart]==None:
        return False

    if ligne_depart<ligne_arrive:
        pas_ligne=1
    else:
        pas_ligne=-1

    if colonne_depart < colonne_arrive:
        pas_colonne=1
    else:
        pas_colonne=-1

    if abs(ligne_depart-ligne_arrive)==abs(colonne_depart-colonne_arrive) and ligne_depart-ligne_arrive!=0:
        for i in range(1,abs(ligne_depart-ligne_arrive)):
            if plateau[ligne_depart+i*pas_ligne][colonne_depart+i*pas_colonne]!=None:
                return False
        return True
    return False

def regle_dame(plateau, case_depart, case_arrive):
    return regle_tour(plateau, case_depart, case_arrive) or regle_fou(plateau, case_depart, case_arrive)

def regle_cavalier(plateau, case_depart, case_arrive):
    ligne_depart, colonne_depart = case_depart
    ligne_arrive, colonne_arrive = case_arrive

    if plateau[ligne_depart][colonne_depart] == None:
        return False

    ecart_ligne = abs(ligne_depart - ligne_arrive)
    ecart_colonne = abs(colonne_depart - colonne_arrive)

    if (ecart_ligne==1 and ecart_colonne==2 ) or (ecart_ligne==2 and ecart_colonne==1):
        return True
    return False

def regle_roi(plateau, case_depart, case_arrive):
    ligne_depart, colonne_depart = case_depart
    ligne_arrive, colonne_arrive = case_arrive

    if plateau[ligne_depart][colonne_depart] == None:
        return False

    ecart_ligne = abs(ligne_depart - ligne_arrive)
    ecart_colonne = abs(colonne_depart - colonne_arrive)

    if (ecart_ligne==0 and ecart_colonne==1) or (ecart_ligne==1 and ecart_colonne==0) or (ecart_ligne==1 and ecart_colonne==1):
        return True
    return False

REGLES = {"pion": regle_pion, "tour": regle_tour,"fou": regle_fou,"dame": regle_dame,"cavalier": regle_cavalier,"roi": regle_roi}


def regle_promotion (plateau,case_depart, case_arrive):

    ligne_depart, colonne_depart = case_depart
    ligne_arrive, colonne_arrive = case_arrive

    if plateau[ligne_depart][colonne_depart] == None:
        return False

    piece_et_couleur_selectionner = plateau[ligne_depart][colonne_depart]
    piece_selectionner = piece_et_couleur_selectionner.split("_")[0]

    if piece_selectionner=="pion" and (ligne_arrive ==0 or ligne_arrive==7 ):
        return True
    return False

def trouver_roi(plateau,couleur):
    for ligne in range(TAILLE_TABLEAU):
        for collone in range(TAILLE_TABLEAU):
            if plateau[ligne][collone] =="roi_"+couleur:
                return ligne, collone

def roi_en_echec(plateau, couleur):
    case_roi = trouver_roi(plateau, couleur)
    couleur_adverse = "noir" if couleur == "blanc" else "blanc"

    for ligne in range(TAILLE_TABLEAU):
        for colonne in range(TAILLE_TABLEAU):
            piece = plateau[ligne][colonne]
            if piece is not None and piece.split("_")[1] == couleur_adverse:
                type_piece = piece.split("_")[0]
                if REGLES[type_piece](plateau, (ligne, colonne), case_roi):
                    return True
    return False

def coup_roi_en_echec(plateau, couleur, case_depart, case_arrive):
    copie_plateau = copy.deepcopy(plateau)
    ligne_depart, colonne_depart = case_depart
    ligne_arrive, colonne_arrive = case_arrive

    copie_plateau[ligne_arrive][colonne_arrive] = copie_plateau[ligne_depart][colonne_depart]
    copie_plateau[ligne_depart][colonne_depart] = None

    return roi_en_echec(copie_plateau, couleur)

def a_un_coup_legal(plateau,couleur):

    piece_possible_a_deplacer=[]

    for ligne in range(TAILLE_TABLEAU):
        for colonne in range(TAILLE_TABLEAU):
            piece = plateau[ligne][colonne]
            if piece is not None and piece.split("_")[1] == couleur:
                piece_possible_a_deplacer.append((ligne, colonne))

    for case_depart in piece_possible_a_deplacer:
        type_piece=plateau[case_depart[0]][case_depart[1]].split("_")[0]
        regle_piece=REGLES.get(type_piece)
        for ligne_d_arriver in range(TAILLE_TABLEAU):
            for colonne_d_arriver in range(TAILLE_TABLEAU):
                case_arriver=(ligne_d_arriver, colonne_d_arriver)
                if regle_capture_et_case_vide(plateau,case_depart,case_arriver) and regle_piece(plateau,case_depart,case_arriver) and not coup_roi_en_echec(plateau, couleur, case_depart, case_arriver):
                    return True
    return False

def regle_roque(plateau, couleur, cote, deplace):
    ligne = 7 if couleur == "blanc" else 0

    if cote == "petit":
        cle_tour = "tour_" + couleur + "_droite"
        colonnes_vides = [5, 6]
    else:
        cle_tour = "tour_" + couleur + "_gauche"
        colonnes_vides = [1, 2, 3]

    if deplace["roi_" + couleur] or deplace[cle_tour]:
        return False

    for colonne in colonnes_vides:
        if plateau[ligne][colonne] != None:
            return False
    return True

def regle_roque_complet(plateau, couleur, cote, deplace):
    if not regle_roque(plateau, couleur, cote, deplace):
        return False

    ligne = 7 if couleur == "blanc" else 0
    pas = 1 if cote == "petit" else -1

    if roi_en_echec(plateau, couleur):
        return False
    if coup_roi_en_echec(plateau, couleur, (ligne, 4), (ligne, 4 + pas)):
        return False
    if coup_roi_en_echec(plateau, couleur, (ligne, 4), (ligne, 4 + 2 * pas)):
        return False
    return True

def suffixe_coup(plateau, couleur):

    if roi_en_echec(plateau, couleur) and not a_un_coup_legal(plateau, couleur):
        suffix = "#"
    elif roi_en_echec(plateau, couleur):
        suffix = "+"
    else:
        suffix = ""
    return suffix

def liste_materiel(plateau):
    liste_materiel_restant=[]
    for colonne in range(TAILLE_TABLEAU):
        for ligne in range(TAILLE_TABLEAU):
            if plateau[ligne][colonne] != None and plateau[ligne][colonne] != "roi_noir" and plateau[ligne][colonne]!="roi_blanc":
                materiel_restant=plateau[ligne][colonne]
                liste_materiel_restant.append(materiel_restant)

    if len(liste_materiel_restant)==0:
        return True
    elif len(liste_materiel_restant)==1 and (liste_materiel_restant[0].split("_")[0] == "cavalier" or liste_materiel_restant[0].split("_")[0] == "fou"):
        return True
    return False

def repetition(plateau, Tour):

    position_plateau=[]

    for ligne in plateau:
        ligne=tuple(ligne)
        position_plateau.append(ligne)

    position_plateau.append(Tour)

    return tuple(position_plateau)


