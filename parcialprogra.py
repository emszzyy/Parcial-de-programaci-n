import random
nota = random.randint(1, 100)
n1 = 60
n2 = 70
n3 = 80
n4 = 90
n5 = 100
clasificación = ""
if nota > 70:
   clasificación = "Aprobado"
   if nota < 60:
        clasificación = ("Reprobado")
   elif nota >= 60 and nota < 80:
        clasificación = "Recuperación"
   elif nota >= 90 and nota < 100:
           clasificación = "Excelente"
   else:
           clasificación = "Muy Bueno"
else:
     clasificación = "Reprobado"
     print ("Su nota es: ", nota)
     print ("Su clasifiación es: ",clasificación)


