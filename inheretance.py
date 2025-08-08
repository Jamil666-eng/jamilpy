# inheretance and multiple inheritance example
class jamildada:
    money = ""
    gari = ""
    bari = ""

class jamildada1(jamildada):
    money1 = ""
    gari1 = ""
    bari1 = ""

class jamildada2(jamildada1):
    money2 = ""
    gari2 = ""
    bari2 = ""

class lily ( jamildada2):
    pass

# Example of using the classes defined above
p = jamildada1()

p.money = "500"
p.gari = "bike"     
print(f"Money: {p.money}, Gari: {p.gari}")

l = lily()

l.money = "1000"
l.gari = "car"
l.bari = "house"
l.money1 = "2000"
l.gari1 = "bike"
l.bari1 = "apartment"
l.money2 = "3000"
l.gari2 = "scooter"
l.bari2 = "villa"

print(f"Money: {l.money}, Gari: {l.gari}, Bari: {l.bari}")
print(f"Money1: {l.money1}, Gari1: {l.gari1}, Bari1: {l.bari1}")
print(f"Money2: {l.money2}, Gari2: {l.gari2}, Bari2: {l.bari2}")