print("Задача 1:")
privet = (" Привет, Python!" )
clean = privet.strip()
print(clean)
print(clean.upper())
print(clean.lower())

print("\nЗадача 2:")
vs = ("Программа")
print(vs[0])
print(vs[8])
print(vs[0:3])
print(vs[::-1])

print("\nЗадача 3:")
fio = ("Иванов Иван Иванович")
delim = fio.split()
for name in delim:
    print(name)
print("|".join(delim))

print("\nЗадача 4:")
katalog = {"яблоко": 80, "груша": 120}
katalog["слива"] = 150
katalog["яблоко"] = 90
del katalog["груша"]
print(katalog)
print(len(katalog))

print("\nЗадача 5:")
profile = {"name": "Аня", "group": "ИВТ-21"}
print(profile["name"])  
print(profile.get("age", "не указан")) 
print("group" in profile)

print("\nЗадача 6:")
success = {"Аня": 85, "Борис": 54, "Вера": 91}
for name, score in success.items():
    if score >= 60:
        print(f"{name} — {score}")

print("\nЗадача 7:")
city = "москва казань москва"
void = {}
for word in city.split():
    void[word] = void.get(word, 0) + 1
for word, count in void.items():
    print(f"{word} {count}")