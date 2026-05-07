class MultiFuncInAI:
    #### list out the items in the list
    def Subfields():
        subflds=["Machine Learning","Neural Networks","Vision","Robotics","Speech Processing","Natural Language Processing"]
        print("Sub-fields in AI are:")
        for i in subflds:
            print(i)

    #### Create a function that checks whether the given number is Odd or Even
    def OddEven():
        num=int(input("Enter a number:"))
        if(num%2==0):
            print(num, " is Even number")
        else:
            print(num, " is Odd number")
   
    #### Create a function that tells elegibility of marriage for male and female according to their age limit like 21 for male and 18 for female
    def Eligible():
        gen=input("Your Gender:")
        age=int(input("Your Age:"))

        if(gen=="Male" and age>20):
            print("ELIGIBLE")
        elif(gen=="Male" and age<20):
            print("NOT ELIGIBLE")
        elif(gen=="Female" and age>17):
            print("ELIGIBLE")
        else:
            print("NOT ELIGIBLE")

    #### calculate the percentage of your 10th mark
    def percentage():
        s1=int(input("Subject1="))
        s2=int(input("Subject2="))
        s3=int(input("Subject3="))
        s4=int(input("Subject4="))
        s5=int(input("Subject5="))
    
        tot=s1+s2+s3+s4+s5
        print("Total : ",tot)
        print("Percentage : ",(tot/5))

    ####print area and perimeter of triangle using functions
    def triangle():
        H=int(input("Height:"))
        B=int(input("Breadth:"))
        Area=(H*B)/2
    
        print("Height:",H)
        print("Breadth:",B)
        print("Area formula: (Height*Breadth)/2")
        print("Area of Triangle: ",Area) 
    
        H1=int(input("Height1:"))
        H2=int(input("Height2:"))
        B1=int(input("Breadth:"))
        peri=H1+H2+B1
    
        print("Perimeter formula: Height1+Height2+Breadth") 
        print("Perimeter of Triangle: ",peri)