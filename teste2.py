print("POMPEU MAROMBA")

altura= float(input("Digite a sua altura"))
peso = float(input("Digite o seu peso"))

imc=peso/ (altura**2)
if imc > 18.5:
    print("abaixo do peso,",imc)

elif imc > 18.5 and imc < 25:
    print("Peso nrmal: ",imc)

else:
    
    print("Obesidade")