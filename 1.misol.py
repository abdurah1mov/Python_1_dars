invaqt = int(input("Sekuntni kiriting -> "))

soat = invaqt // 3600
minut = (invaqt % 3600) // 60
sekunt = invaqt % 60

print("Soat ->",soat,"Minut ->",minut,"Sekunt ->",sekunt)