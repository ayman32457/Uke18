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