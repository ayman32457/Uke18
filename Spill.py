navn = input("Hva heter du?")
alder = input("Hvor gammel er du?")
favorittmat = input("Hva er din favorittmat?")


print ("hei jeg heter ", navn )
print ("jeg er ", alder, "år gammel")
print ("min favorittmat er ", favorittmat)


alder =int(input("hvor gammel er du?"))
if alder < 13:
    print ("du er mindreårig")
elif alder > 18:
    print ("Du er gammel nok!")


spm1 = input("liker du fotball?(ja/nei): ") 
spm2 = input("liker du basketball?(ja/nei): ")
spm3 = input("liker du håndball?(ja/nei): ")

if spm1 == "ja":
    print ("du liker fotball")
elif spm2 == "ja":
    print ("du liker basketball")
elif spm3 == "ja":
    print ("du liker håndball")



for i in range (1, 10): 
    print ("runde", i)

import random 
tall = random.randint(1, 100)
forsøk = 0 

while True:
    gjett = input("Gjett et tall mellom 1 og 100 : ")
    forsøk = forsøk + 1

if gjett <  tall: 
    print ("høyere!")
elif gjett > tall: 
    print ("lavere!")
else: 
    print ("riktig!")



def vis_resultat(forsok):
    print("riktig!")
    print("du brukte", forsok, "forsøk")



def main():
    start_spill()
    forsok = gjet_tall()
    vis_resultat(forsok)


main()


