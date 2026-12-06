etudiants = {
    "Ali": 15,
    "Sara": 12,
    "Hibarra":20,
    "Madjida":0,
    "Youssef": 17
}
print("Liste des étudiants et leurs notes :")
for nom, note in etudiants.items():

    if note >= 16:
        mention = "Excellent"
    elif note >= 12:
        mention = "Bien"
    elif note >= 10:
        mention = "Passable"
    else:
        mention = "Insuffisant"
        
    print(nom, "a la note de", note, "-> Mention :", mention)
total = sum(etudiants.values())
moyenne = total / len(etudiants)
print("La moyenne de la classe est :", moyenne) 