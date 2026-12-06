etudiants = {
    "Ali": 15,
    "Sara": 12,
    "Hibarra":20,
    "Madjida":0,
    "Youssef": 17
}
print("Liste des étudiants et leurs notes :")
for nom, note in etudiants.items():
    print(nom, "a la note de", note)
total = sum(etudiants.values())
moyenne = total / len(etudiants)
print("La moyenne de la classe est :", moyenne) 