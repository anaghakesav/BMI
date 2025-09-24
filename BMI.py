class profile:

    def __init__(self,name,height,weight):

        self.name=name
        self.weight=weight
        self.height=height
        # self.bmi=bmi


    def calculate_bmi(self):

        self.bmi=round(self.weight / ((self.height / 100) ** 2), 2)
        return self.bmi

    def classify(self):

        if self.bmi < 18.5:
          return "Underweight"
        elif 18.5 <= self.bmi < 25:
          return "Normal weight"
        elif 25 <= self.bmi < 30:
          return "Overweight"
        else:
          return "Obese"



        
def how_to_maintain(category):
   
   suggestions = {
        "Underweight": {
            "food": [
                "Whole milk and dairy products",
                "Nuts and nut butters",
                "Rice, pasta, and whole grains",
                "Lean meats and protein-rich foods"
            ],
            "exercise": [
                "Light strength training",
                "Yoga for flexibility",
                "Pilates for muscle tone"
            ]
        },
        "Normal weight": {
            "food": [
                "Balanced diet with fruits and vegetables",
                "Whole grains and lean proteins",
                "Healthy fats like avocado and olive oil"
            ],
            "exercise": [
                "30 min brisk walking daily",
                "Cycling or swimming",
                "Light strength training"
            ]
        },
        "Overweight": {
            "food": [
                "High-fiber vegetables",
                "Lean protein like chicken, fish, tofu",
                "Cut down on sugar and refined carbs"
            ],
            "exercise": [
                "Cardio workouts (jogging, cycling)",
                "HIIT (High-Intensity Interval Training)",
                "Bodyweight strength exercises"
            ]
        },
        "Obese": {
            "food": [
                "Low-calorie nutrient-dense foods",
                "Fresh vegetables and fruits",
                "Avoid sugary drinks and fried foods"
            ],
            "exercise": [
                "Low-impact cardio (walking, swimming)",
                "Light resistance training",
                "Stretching exercises"
            ]
        }
    }
   return suggestions.get(category, {"food": [], "exercise": []})

name = input("Enter your name: ")
height = float(input("Enter your height in cm: "))
weight = float(input("Enter your weight in kg: "))


user = profile(name, height, weight)

bmi_value = user.calculate_bmi()
category = user.classify()
tips=how_to_maintain(category)


print(f"\n{name}'s BMI is: {bmi_value}")
print(f"Category: {category}")
print("\n FOOD SUGGESTIONS")
for food in tips["food"]:
   print(food)

print("\n EXERCISE SUGGESTIONS")
for exercise in tips["exercise"]:
   print(exercise)
   