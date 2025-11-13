import random
import time
import os
os.system('cls')
aksia = {'A': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, '10': 10, 'J': 10, 'Q': 10, 'K': 10}

print('Καλωσήρθατε στο Matching Game!')

def number_of_players():
    #zhtaei arithmo paiktwn kai efoson einai thetikos ton epistrefei
    x = int(input('Δώσε αριθμό παικτών:'))
    while x <= 0:
        print('Δώσατε άκυρο αριθμό παικτών.Προσπαθήστε ξανά.')
        x = int(input('Δώσε αριθμό παικτών:'))
    return x

def names(players):
    #pairnei ton arithmo twn paiktwn, zhtaei ta onomata tous kai ta epistrefei se lista alfavhtika taksinomhmena
    namelist=[]
    for i in range(players):
        x=str(input('Δώστε όνομα παίκτη με λατινικούς χαρακτήρες:'))
        namelist.append(x)
    namelist.sort()
    return namelist

def level_of_difficulty():
    #zhtaei arithmo pou analogei sto level kai to epistrefei an plhrei ta krithria
    level = int(input('Δώστε επίπεδο δυσκολίας:Εύκολο (1) Μέτριο (2) Δύσκολο (3):'))
    while level <= 0 or level >= 4:
        print('Δώσατε άκυρο αριθμό παικτών.Προσπαθήστε ξανά.')
        level = int(input('Δώστε επίπεδο δυσκολίας:Εύκολο (1) Μέτριο (2) Δύσκολο (3):'))
    return level

def board(level,condition):
    #pairnei ton arithmo pou analogei sto level kai thn katastash('open' 'h 'closed') twn fyllwn kai epistrefei mia lista me ola ta fylla pou apaitountai kai ta stoixeia tous
    card_board = []
    symbols = ['♥', '♦', '♣', '♠']
    for i in symbols:
        if level == 1:
            card_board.append(['10', i, 10, '10' + i, condition])
            card_board.append(['J', i, 10, 'J' + i, condition])
            card_board.append(['Q', i, 10, 'Q' + i, condition])
            card_board.append(['K', i, 10, 'K' + i, condition])
        elif level == 2:
            card_board.append(['A', i, 1, 'A' + i, condition])
            for j in range(2, 11):
                card_board.append([str(j), i, j, str(j) + i,condition ])
        else:
            card_board.append(['A', i, 1, 'A' + i, condition])
            for j in range(2, 11):
                card_board.append([str(j), i, j, str(j) + i, condition])
            card_board.append(['J', i, 10, 'J' + i, condition])
            card_board.append(['Q', i, 10, 'Q' + i, condition])
            card_board.append(['K', i, 10, 'K' + i, condition])
    return card_board

def board_to_print(pinakas):
    #pairnei thn lista me ta fylla kai emfanhzei ton analogo pinaka
    x = pinakas
    boardweneed = []
    condition_board=[]
    for m in x:
        boardweneed.append(m[3])
        condition_board.append(m[4])
    if level == 1:
        x = 5
    elif level == 2:
        x = 11
    else:
        x = 14
    for i in range(1, x):
        if i == 1:
            print('  ', i, end="       ")
        else:
            if i > 9:
                print(i, end="      ")
            else:
                print(i, end="       ")
    print('\n')
    m = 0
    grammh = 1
    for i in range(4):
        print(grammh, end="  ")
        grammh += 1
        for j in range(x - 1):
            if condition_board[m] == 'closed':
                print('X', end="       ")
            else:
                if len(boardweneed[m]) == 3:
                    print(*boardweneed[m], end="   ")
                else:
                    print(*boardweneed[m], end="     ")
            m += 1
        print('\n')
    return boardweneed

def game_over(pinakas):
    #pairnei thn lista me ta fylla kai eksetazei an exoun anoixtei ola ta fylla kai prepei na termatistei to paixnidi
    for i in range(len(pinakas)):
        if pinakas[i][4]=='closed':
            return False
    return True

players = number_of_players()                                    #arithmos paiktwn
os.system('cls')
pnames=names(players)                                            #lista me alfavhtika taksinomhmena ta onomata
os.system('cls')
level = level_of_difficulty()                                    #arithmos pou analogei sto level
os.system('cls')
pinakas = board(level,'open')                                    #lista fyllwn me ta stoixeia tous
random.shuffle(pinakas)                                          #anakatema fyllwn
os.system('cls')
printed_pinakas = board_to_print(pinakas)                        #arxikh emfanish tou pinaka me anoigmena fylla


"""ENHMERWSH PAIKTWN GIA THN SEIRA ME THN OPOIA THA PAIKSOUN"""
print('Παίζετε με την εξής σειρά:')
for i in range(players):
    print('Ο/Η ' + pnames[i] + ' είναι ο '+ str(i+1) +'ος παίκτης')

"""KALESMA GIA ENARKSH PAIXNIDIOY KAI GYRISMA OLWN TWN KARTWN"""
k = input('Πάτα Enter για να ξεκινήσει το παιχνίδι.')
print('\n')
if k != None:
    os.system('cls')
    for i in range(len(pinakas)):
        pinakas[i][4]='closed'
    printed_pinakas = board_to_print(pinakas)

"""ARXIKOPOIHSH PONTWN GIA KATHE PAIKTH"""
pontoi = []
for i in range(players):
    pontoi.append(0)

"""ARXIKOPOIHSH ARITHMOY STILWN"""
i = 1
card = 1
if len(pinakas) == 16:
    stiles = 4
elif len(pinakas) == 40:
    stiles = 10
else:
    stiles = 13


"""DOMH TOY PAIXNIDIOY"""
while game_over(pinakas)==False:
    g = int(input(pnames[i-1]+' δώσε γραμμή ' + str(card) + 'ης κάρτας(πχ 1):'))
    while g > 4:
        print('Λάθος αριθμός γραμμής.Παρακαλώ δώστε έγκυρο αριθμό γραμμής!')
        g = int(input(pnames[i-1] + ' δώσε γραμμή ' + str(card) + 'ης κάρτας(πχ 1):'))
    s = int(input(pnames[i-1] + ' δώσε στήλη ' + str(card) + 'ης κάρτας(πχ 3):'))
    while s > stiles:
        print('Λάθος αριθμός στήλης.Παρακαλώ δώστε έγκυρο αριθμό στήλης!')
        s = int(input(pnames[i-1] + ' δώσε στήλη ' + str(card) + 'ης κάρτας(πχ 3):'))
    while pinakas[(g - 1) * stiles + s - 1][4] == 'open':
        print('Η κάρτα είναι ήδη γυρισμένη,παρακαλώ ξαναπροσπαθήστε')
        g = int(input(pnames[i-1] + ' δώσε γραμμή ' + str(card) + 'ης κάρτας(πχ 1):'))
        while g > 4:
            print('Λάθος αριθμός γραμμής.Παρακαλώ δώστε έγκυρο αριθμό γραμμής!')
            g = int(input(pnames[i-1] + ' δώσε γραμμή ' + str(card) + 'ης κάρτας(πχ 1):'))
        s = int(input(pnames[i-1] + ' δώσε στήλη ' + str(card) + 'ης κάρτας(πχ 3):'))
        while s > stiles:
            print('Λάθος αριθμός στήλης.Παρακαλώ δώστε έγκυρο αριθμό στήλης!')
            s = int(input(pnames[i-1] + ' δώσε στήλη ' + str(card) + 'ης κάρτας(πχ 3):'))
    os.system('cls')
    pinakas[(g - 1) * stiles + s - 1][4] = 'open'
    printed_pinakas = board_to_print(pinakas)
    f1 = pinakas[(g - 1) * stiles + s - 1][0]
    card += 1
    g2 = int(input(pnames[i-1] + ' δώσε γραμμή ' + str(card) + 'ης κάρτας(πχ 1):'))
    while g2 > 4:
        print('Λάθος αριθμός γραμμής.Παρακαλώ δώστε έγκυρο αριθμό γραμμής!')
        g2 = int(input(pnames[i-1] + ' δώσε γραμμή ' + str(card) + 'ης κάρτας(πχ 1):'))
    s2 = int(input(pnames[i-1] + ' δώσε στήλη ' + str(card) + 'ης κάρτας(πχ 3):'))
    while s2 > stiles:
        print('Λάθος αριθμός στήλης.Παρακαλώ δώστε έγκυρο αριθμό στήλης!')
        s2 = int(input(pnames[i-1] + ' δώσε στήλη ' + str(card) + 'ης κάρτας(πχ 3):'))
    while pinakas[(g2 - 1) * stiles + s2 - 1][4] == 'open':
        print('Η κάρτα είναι ήδη γυρισμένη,παρακαλώ ξαναπροσπαθήστε')
        g2 = int(input(pnames[i-1] + ' δώσε γραμμή ' + str(card) + 'ης κάρτας(πχ 1):'))
        while g2 > 4:
            print('Λάθος αριθμός γραμμής.Παρακαλώ δώστε έγκυρο αριθμό γραμμής!')
            g2 = int(input(pnames[i-1] + ' δώσε γραμμή ' + str(card) + 'ης κάρτας(πχ 1):'))
        s2 = int(input(pnames[i-1] + ' δώσε στήλη ' + str(card) + 'ης κάρτας(πχ 3):'))
        while s2 > stiles:
            print('Λάθος αριθμός στήλης.Παρακαλώ δώστε έγκυρο αριθμό στήλης!')
            s2 = int(input(pnames[i-1] + ' δώσε στήλη ' + str(card) + 'ης κάρτας(πχ 3):'))
    os.system('cls')
    pinakas[(g2 - 1) * stiles + s2 - 1][4] = 'open'
    printed_pinakas = board_to_print(pinakas)
    time.sleep(1)
    f2 = pinakas[(g2 - 1) * stiles + s2 - 1][0]
    if f1==f2:
        pontoi[i - 1] += aksia[f1]
        print('Σωστή επιλογή.Κέρδισες '+str(aksia[f1])+' πόντους.'+pnames[i-1]+' έχεις συγκεντρώσει '+str(pontoi[i-1])+' πόντους')
        if f1=='J':
            if game_over(pinakas) == False:
                print('Δύο Βαλέδες: '+pnames[i-1]+' παίξε πάλι')
                i-=1
        elif f1=='K':
            if i+1>players:
                epomenos=1
                paraepomenos=2
            elif i+2>players:
                epomenos=i+1
                paraepomenos=1
            else:
                epomenos=i+1
                paraepomenos=i+2
            if game_over(pinakas)==False:
                print('Δύο Ρηγάδες: Ο επόμενος παίκτης ('+pnames[epomenos-1]+') χάνει την σειρά του.'+pnames[paraepomenos-1] +' σειρά σου')
            if i==players:
                i=1
            else:
                i+=1
    elif (f1=='Q' and f2=='K') or (f1=='K' and f2=='Q'):
        print('Ρήγας με Ντάμα: '+ pnames[i-1]+ ' γύρνα και τρίτη κάρτα')
        g3 = int(input(pnames[i-1]+ ' δώσε γραμμή 3ης κάρτας(πχ 1):'))
        while g3 > 4:
            print('Λάθος αριθμός γραμμής.Παρακαλώ δώστε έγκυρο αριθμό γραμμής!')
            g3 = int(input(pnames[i-1] + ' δώσε γραμμή 3ης κάρτας(πχ 1):'))
        s3 = int(input(pnames[i-1] + ' δώσε στήλη 3ης κάρτας(πχ 3):'))
        while s3 > stiles:
            print('Λάθος αριθμός στήλης.Παρακαλώ δώστε έγκυρο αριθμό στήλης!')
            s3 = int(input(pnames[i-1] + ' δώσε στήλη 3ης κάρτας(πχ 3):'))
        while pinakas[(g3 - 1) * stiles + s3 - 1][4] == 'open':
            print('Η κάρτα είναι ήδη γυρισμένη,παρακαλώ ξαναπροσπαθήστε')
            g3 = int(input(pnames[i-1] + ' δώσε γραμμή 3ης κάρτας(πχ 1):'))
            while g3 > 4:
                print('Λάθος αριθμός γραμμής.Παρακαλώ δώστε έγκυρο αριθμό γραμμής!')
                g3 = int(input(pnames[i-1] + ' δώσε γραμμή 3ης κάρτας(πχ 1):'))
            s3 = int(input(pnames[i-1] + ' δώσε στήλη 3ης κάρτας(πχ 3):'))
            while s3 > stiles:
                print('Λάθος αριθμός στήλης.Παρακαλώ δώστε έγκυρο αριθμό στήλης!')
                s3 = int(input(pnames[i-1] + ' δώσε στήλη 3ης κάρτας(πχ 3):'))
        os.system('cls')
        pinakas[(g3 - 1) * stiles + s3 - 1][4] = 'open'
        printed_pinakas = board_to_print(pinakas)
        time.sleep(1)
        f3 = pinakas[(g3 - 1) * stiles + s3 - 1][0]
        if f1==f3:
            pontoi[i-1] += aksia[f3]
            print('Σωστή επιλογή.Κέρδισες ' + str(aksia[f3]) + ' πόντους.'+ pnames[i-1] +' έχεις συγκεντρώσει '+str(pontoi[i-1])+' πόντους')
            time.sleep(1)
            os.system('cls')
            pinakas[(g2 - 1) * stiles + s2 - 1][4] = 'closed'
            printed_pinakas = board_to_print(pinakas)
        elif f2==f3:
            pontoi[i - 1] += aksia[f3]
            print('Σωστή επιλογή.Κέρδισες ' + str(aksia[f3]) + ' πόντους.'+ pnames[i-1]  + ' έχεις συγκεντρώσει ' + str(pontoi[i - 1]) + ' πόντους')
            time.sleep(1)
            os.system('cls')
            pinakas[(g - 1) * stiles + s - 1][4] = 'closed'
            printed_pinakas = board_to_print(pinakas)
        else:
            print('Λάθος επιλογή')
            time.sleep(2)
            os.system('cls')
            pinakas[(g - 1) * stiles + s - 1][4] = 'closed'
            pinakas[(g2 - 1) * stiles + s2 - 1][4] = 'closed'
            pinakas[(g3 - 1) * stiles + s3 - 1][4] = 'closed'
            printed_pinakas = board_to_print(pinakas)
    else:
        print('Λάθος επιλογή')
        time.sleep(2)
        os.system('cls')
        pinakas[(g - 1) * stiles + s - 1][4] = 'closed'
        pinakas[(g2 - 1) * stiles + s2 - 1][4] = 'closed'
        printed_pinakas = board_to_print(pinakas)
    if i+1>players:
        i=1
    else:
        i+=1
    card=1

"""EYRESH NIKHTH 'H NIKHTWN KAI EMFANHSH TOY/TOYS """
max_pontoi=0
winners=[]
for k in range(len(pontoi)):
    if pontoi[k]>max_pontoi:
        max_pontoi=pontoi[k]
        winner=pnames[k]
        y=k
winners=[winner]
for k in range(len(pontoi)):
    if k==y:
        continue
    if pontoi[k]==max_pontoi:
        winners.append(pnames[k])
if len(winners)==1:
    time.sleep(2)
    print('GAME OVER!! Ο/Η '+winner+' κέρδισε το παιχνίδι συγκεντρώνοντας '+str(max_pontoi)+' πόντους!!!')
else:
    time.sleep(2)
    print('GAME OVER!! ΙΣΟΠΑΛΙΑ!',end=" ")
    print(*winners[0:], end=" ")
    print('ισοβάθμισαν συγκεντρώνοντας '+str(max_pontoi)+' πόντους ο καθένας!!!')