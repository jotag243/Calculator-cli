# calculatrice CLI en python
from operations import addition, soustraction, division,multiplication

def main():

    print("Bienvenue dans la calculatrice CLI en python!\n")

    def checkOpertor(op):
        operator =("+", "-", "/", "*")
        while(op  not in operator ):
            print("\nOperation de calcul non permit, veuillez entrer un methode de calcul accepeter! \n")
            op = input("Veuillez reesayer! : ")
        
        return op

    def isThisNumber(numb):
        while True:
            try:
                numb = float(numb)
                return numb
            except ValueError:
                print("la valeur entrer n'est pas un chiffre ou un nombre reesayer!\n")
                numb = input("Veuillez reesayer! : ")
        # return entry()


    def entry():

        num1 = input("veuillez saisir le premier nombre a calculer : ")
        num1 =isThisNumber(num1)

        operator = checkOpertor(input("Veuillez saisir l'operation a effectuer (+,-, *, /) : "))

        num2= input("veuillez saisir le second nombre a calculer : ")
        num2 = isThisNumber(num2)
        return num1,num2,operator



    num1,num2,ope = entry()

# Main calculator
    def calculator(a,b,op):
        match op:
            case "+":
                rslt= addition(a,b)
                return rslt
            case "-":
                rslt = soustraction(a,b)
                return rslt
            case "/":
                rslt = division(a,b)
                return rslt
            case "*":
                rslt = multiplication(a,b)
                return rslt
            case _:
                print("Operation de calcul non permit, veuillez entrer un methode de calcul accepeter! ")

    
    
    rslt = calculator(num1,num2, ope)

    def  displayResult(rslt):
        print(f"\nResultat : {rslt}\n")
    displayResult(rslt)

    def iscalculDone(rslt):
    
        # print(f"\nResultat : {rslt}\n")

        demand=input("voulez-vous continuez a partir du calcule precedent? (O ou Y pour continuer | N pour arret) :")
        while True:
            if (demand.lower() in ('y','o')):
                print(demand)
                a = rslt
                op = checkOpertor(input("Quel operation voulez-vous effectuer au calcul precedent, (+,-, *, /)? : "))
       
                b = input("Entrez le deuxieme nombre : ")
                b = isThisNumber(b)
                rslt = calculator(a,b,op)
                displayResult(rslt)

                demand=input("voulez-vous continuez a partir du calcule precedent? (O ou Y pour continuer | N pour arret) :")
                
            elif (demand.lower() == 'n'):
                print("\nD'accord!\n")
                demand = input("Entrer q pour quitter ou r pour recommencer le calcul de zero : ")
            elif (demand.lower() == "q"):
                print(demand)
                print('Bye!')
                break
            elif (demand.lower() == "r"):
                print(demand)
                a,b,op = entry()
                rslt = calculator(a,b,op)
                displayResult(rslt)
                demand=input("voulez-vous continuez a partir du calcule precedent? (O ou Y pour continuer | N pour arret) :")
            else:
                print("commande non reconnue, veuillez reesayer!")
                demand = input("\nEntrer q pour quitter ou r pour recommencer le calcul de zero : \n")


    iscalculDone(rslt)        

main()


