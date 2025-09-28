# Es anagrama? amor roma es anagrama
def esAnagrama(palabra1, palabra2):
    valor = False
    palabra1 = palabra1.lower()
    palabra2 = palabra2.lower()
    if palabra1 != palabra2:
        palabra11 = []
        palabra22 =  []
        for caracter in palabra1:
            palabra11.append(caracter)
        for caracter in palabra2:
            palabra22.append(caracter)
        for i in range(0,len(palabra11)):
            caracter = palabra1[i]
            palabra22.remove(caracter)
        if(len(palabra22)==0):
            valor = True
    return valor


print(esAnagrama("amor", "ROmA"))