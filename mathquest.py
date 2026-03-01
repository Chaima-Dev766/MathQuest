import random 

class Question :
    def __init__(self, text, options, answer, explication):
        self.__text = text 
        self.__options = options 
        self.__answer = answer 
        self.__explication = explication

    def afficher_question(self):
        print(self.__text)
        for i, option in enumerate(self.__options):
            print(f"{i+1}.{option}")

    def verifier_reponse(self, user_answer):
        return user_answer == self.__answer
    
    def donner_explication(self):
        print(self.__explication)

class Quizz:
    def __init__(self, questions,):
        self.__questions = questions 
        self.__score =  0 


    def start(self) :
        print("Bienvenue,Commencez à jouer !!")
        random.shuffle(self.__questions)
        for questions in self.__questions :
             questions.afficher_question()
             user_answer = input('selectionner votre réponse !')
             if questions.verifier_reponse(int(user_answer)) :
                 print("bonne réponse")
                 questions.donner_explication()
                 self.__score += 1 
                       
             else :
                 print("mauvaise réponse")
                 questions.donner_explication()
            
    def aff_score_final(self):
        print(f'Le quizz est finit voici vos résulat !! :{self.__score}/{len(self.__questions)}')
        play_again = input('Voulez vous rejouer? entrer Oui ou Non!')
        if play_again.lower() == 'yes' :
            self.start() 
        else :
            exit()


question1 = Question("Qu’est-ce qu’une proposition logique ?", ['Une opinion personnelle', 'Une phrase toujours vraie','Une phrase qui peut être vraie ou fausse', 'Une phrase longue'],3,"Une proposition logique est une phrase à laquelle on peut attribuer une valeur de vérité : vraie ou fausse. C’est la base des conditions en programmation (if)")
question2 = Question("Si A = vrai et B = faux, que vaut A ET B ?",['vrai','faux','vraie si uniquement si B est vrai','indéterminé'],2,"L’opérateur ET est vrai seulement si A et B sont vrais. En programmation, c’est l’opérateur and")
question3 = Question("Que vaut NON(vraie)?",['vrai','faux','0','1'],2,"l'opérateur NON inverse la valeur logique. C'est l'équivalent de not en Python")
question4 = Question("Quelle situation correspond à A ⇒ B ?",['A et B sont toujours vrais','Si A est vrai alors B est vrai','B est vrai avant A','A et B sont faux'],2,"L'implication signifie : Si A est vrai, alors B doit l'être aussi. C'est la structure de base des règles logiques et algorithmiques")
question5 = Question("Soit f(x) = 2x + 1. Calculer f(3).",['5','6','7','8'],3,"On remplace x par 3 : f(3) = 2x3 + 1 = 7")
question6 = Question("Une fonction est :",['Un nombre','Une règle qui associe un nombre à un autre','un graphique','une équation sans x'],2,"Une fonction prend une entrée et renvoie une sortie comme en programmation")
question7 = Question("Si le coefficient de x est positif dans f(x)=ax+b,la fonction est:",['Décroissante','Constante','Croissante','Aléatoire'],3,"Quand a > 0,la fonction augmente quand x augmente")
question8 = Question("La probabilité d'un évenement impossible",['1','0','0,5','-1'],2,"Une probabilité est toujours comprise entre 0 et 1,0 signifie impossible")
question9 = Question("On lance une pièce équilibrée,Quelle est la probabilité d'obtenir pile?",['0','1','1/2','2'],3,"Il y'a 2 issues possibles et 1 favorable donc P = 1/2")
question10 = Question("Quelle est la négation correcte de l'énoncé suivant? : Pour tout réel x, x² ≥ 0 ",['Pour tout réel x, x² < 0','Il existe un réel x tel que x² < 0','Il existe un réel x tel que x² ≥ 0','Aucun réel ne vérifie x² ≥ 0'],2,"La négation de : pour tout,est : il existe au moins un. On ne change pas l'énoncé n'importe comment : on inverse le quantificateur et l'inégalité c'est une base du raisonnement par l'absurde")

quizz = Quizz([question1,question2,question3,question4,question5,question6,question7,question8,question9,question10])

quizz.start()

