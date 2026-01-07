#Write a program to create two classes for two different countries that consist of three methods to display the following information of respective country 
# - capital, language and type of country.
#  Then, use Polymorphism to create a common interface for both classes.
class america:
    def __init__(self,capital,language,type_country):
        self.capital=capital
        self.language=language
        self.type_country=type_country
    def display(self):
        print("The capital of the country is ",self.capital)
        print("The language of the country is ",self.language)
        print("The type of the country is ",self.type_country)
class India:
    def __init__(self,capital,language,type_country):
        self.capital=capital
        self.language=language
        self.type_country=type_country
    def display(self):
        print("The capital of the country is ",self.capital)
        print("The language of the country is ",self.language)
        print("The type of the country is ",self.type_country)
America=america("Washington","English","Developing")
india=India("Dehli","Hindi","Developing")
America.display()
india.display()


        