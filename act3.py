class nigeria():
    def capital(self):
        print("Abuja is the capital of Nigeria")
    def language(self):
        print("The official language of Nigeria is English")
    def type(self):
        print("Nigeria is a developing country")

class zambia():
    def capital(self):
        print("Lusaka is the capital of Zambia")
    def language(self):
        print("The official language of Zambia is English")
    def type(self):
        print("Zambia is a developing country")

obj_nigeria=nigeria()
obj_zambia=zambia()

for country in (obj_nigeria, obj_zambia):
    country.capital()
    country.language()
    country.type()