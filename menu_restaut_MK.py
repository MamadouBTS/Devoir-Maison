print("Le restaut de Mamadou")

print("Les entrées:")
print("1- Meister (8 euros)")
print("2- Otacos (3 euros)")
print("3- Gladalle (9 euros)")
print("4- Chicken spot (11 euros)")

choix_entree = input("Choisir votre entrée: ")
if choix_entree == "1":
    prix_entree = 8
    print("Vous avez choisi: Meister")
elif choix_entree == "2":
    prix_entree = 3
    print("Vous avez choisi: Otacos")
elif choix_entree == "3":
    prix_entree = 9
    print("Vous avez choisi: Gladalle")
else:
    prix_entree = 11
    print("Vous avez choisi: Chicken spot")

print("Les plats:")
print("1- Friture de poissons (25 euros)")
print("2- Bavette de veau (19 euros)")
print("3- Saumon à la plancha (22 euros)")
print("4- thieb (16 euros)")

choix_plat = input("Choisir votre plat: ")
if choix_plat == "1":
    prix_plat = 25
    print("Vous avez choisi: Friture de poissons")
elif choix_plat == "2":
    prix_plat = 19
    print("Vous avez choisi: Bavette de veau")
elif choix_plat == "3":
    prix_plat = 22
    print("Vous avez choisi: Saumon à la plancha")
else:
    prix_plat = 16
    print("Vous avez choisi: thiebe")

print("Les desserts:")
print("1- Thiakiry (3 euros)")
print("2- Tiramisu (1.50 euros)")
print("3- Glace au chocolat (2 euros)")
print("4- yaourt (1 euros)")

choix_dessert = input("Choisir votre dessert: ")
if choix_dessert == "1":
    prix_dessert = 3
    print("Vous avez choisi: Thiakiry")
elif choix_dessert == "2":
    prix_dessert = 1.50
    print("Vous avez choisi: Tiramisu")
elif choix_dessert == "3":
    prix_dessert = 2
    print("Vous avez choisi: Glace au chocolat")
else:
    prix_dessert = 1
    print("Vous avez choisi: yaourt")

total = prix_entree + prix_plat + prix_dessert #cumule au totale les prix des plats en faisaint une addition 
print("Total à payer:", total, "euro") # puis avec le 'print' on affiche le totale de se qui a été choisie

