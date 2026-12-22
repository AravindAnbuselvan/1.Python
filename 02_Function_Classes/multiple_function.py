class SubfieldsInAI():
	def Subfields():
		List=['Machine Learning','Neural Networks','Vision','Robotics','Speech Processing','Natural Language Processing']
		print("sub-fields in AI are:")
		for temp in List:
			print(temp)

class OddEven():
    def OddEven():
        Num1=int(input("Enter a number : "))
        if Num1%2 == 0:
            print ( Num1,"is Even number")

class ElegiblityForMarriage():
	def Elegible():
		gender=input("Your Gender: ")
		age=int(input("Your age: "))
		if gender == "male":
			if age < 21:
				print("NOT ELIGIBLE")
			else:
				print("ELIGIBLE")
		if gender == "female":
			if age < 18:
				print("NOT ELIGIBLE")
			else:
				print("ELIGIBLE")
				
class FindPercent():
	def percentage():
		Subject1= 98
		Subject2= 87
		Subject3= 95
		Subject4= 95
		Subject5= 93
		print("Subject1= ",Subject1)
		print("Subject2= ",Subject2)
		print("Subject3= ",Subject3)
		print("Subject4= ",Subject4)
		print("Subject5= ",Subject5)
		Total=Subject1+Subject2+Subject3+Subject4+Subject5
		Percentage=Total/5
		print("Total : ",Total)
		print("Percentage : ",Percentage)
		
class triangle():    
    def triangle_area():
        Height=32
        Breadth=34
        print("Height: ",Height)
        print("Breadth: ",Breadth)
        Area=(Height*Breadth)/2
        print("Area of Triangle:",Area)
    def perimeter_of_Triangle():
        Height1=2
        Height2=4
        Breadth=4
        print("Height1: ",Height1)
        print("Height2: ",Height2)
        print("Breadth: ",Breadth)
        Perimeter=Height1+Height2+Breadth
        print("Perimeter of Triangle:",Perimeter)