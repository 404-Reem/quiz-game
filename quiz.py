# Quiz Game - 200 general knowledge questions
# Run it with: python3 quiz.py

import random

questions = [
    # Geography and capitals
    ("What is the capital of France?", "Paris"),
    ("What is the capital of Japan?", "Tokyo"),
    ("What is the capital of Egypt?", "Cairo"),
    ("What is the capital of Syria?", "Damascus"),
    ("What is the capital of the United Kingdom?", "London"),
    ("What is the capital of Italy?", "Rome"),
    ("What is the capital of Spain?", "Madrid"),
    ("What is the capital of Germany?", "Berlin"),
    ("What is the capital of Russia?", "Moscow"),
    ("What is the capital of China?", "Beijing"),
    ("What is the capital of India?", "New Delhi"),
    ("What is the capital of Brazil?", "Brasilia"),
    ("What is the capital of Canada?", "Ottawa"),
    ("What is the capital of Australia?", "Canberra"),
    ("What is the capital of Turkey?", "Ankara"),
    ("What is the capital of Greece?", "Athens"),
    ("What is the capital of Portugal?", "Lisbon"),
    ("What is the capital of the Netherlands?", "Amsterdam"),
    ("What is the capital of Sweden?", "Stockholm"),
    ("What is the capital of Norway?", "Oslo"),
    ("What is the largest country in the world by area?", "Russia"),
    ("What is the smallest country in the world?", "Vatican City"),
    ("What is the longest river in the world?", "Nile"),
    ("What is the largest ocean in the world?", "Pacific"),
    ("What is the highest mountain in the world?", "Everest"),
    ("On which continent is Egypt?", "Africa"),
    ("On which continent is Brazil?", "South America"),
    ("What is the largest island in the world?", "Greenland"),
    ("What is the largest hot desert in the world?", "Sahara"),
    ("How many continents are there?", "7"),
    # Science and nature
    ("What is the largest planet in the solar system?", "Jupiter"),
    ("What is the closest planet to the Sun?", "Mercury"),
    ("How many planets are in the solar system?", "8"),
    ("What is the chemical symbol for water?", "H2O"),
    ("What gas do we breathe to stay alive?", "Oxygen"),
    ("How many colours are in a rainbow?", "7"),
    ("At what temperature does water boil in Celsius?", "100"),
    ("At what temperature does water freeze in Celsius?", "0"),
    ("What is the fastest land animal?", "Cheetah"),
    ("What is the largest animal in the world?", "Blue whale"),
    ("What is the tallest land animal?", "Giraffe"),
    ("How many legs does a spider have?", "8"),
    ("Which animal is called the king of the jungle?", "Lion"),
    ("Which flightless bird lives in Antarctica?", "Penguin"),
    ("How many hearts does an octopus have?", "3"),
    ("What metal is liquid at room temperature?", "Mercury"),
    ("What is the hardest natural material?", "Diamond"),
    ("What is the red planet?", "Mars"),
    ("What is the blue planet?", "Neptune"),
    ("How many moons does Earth have?", "1"),
    ("What galaxy do we live in?", "Milky Way"),
    ("Who is famous for the apple and gravity story?", "Newton"),
    ("Who developed the theory of relativity?", "Einstein"),
    ("What is the chemical symbol for gold?", "Au"),
    ("What is the chemical symbol for silver?", "Ag"),
    ("What is the chemical symbol for iron?", "Fe"),
    ("What is the pH of pure water?", "7"),
    ("Who invented the practical light bulb?", "Edison"),
    ("Who invented the telephone?", "Graham Bell"),
    ("In what year did the Titanic sink?", "1912"),
    ("How fast does light travel in km per second, roughly?", "300000"),
    # Human body
    ("How many bones does an adult human have, roughly?", "206"),
    ("What is the largest organ of the human body?", "Skin"),
    ("How many teeth does an adult human have?", "32"),
    ("Which organ pumps blood around the body?", "Heart"),
    ("How many chambers does the heart have?", "4"),
    ("What is the smallest bone in the body?", "Stapes"),
    ("Which organ is responsible for thinking?", "Brain"),
    ("How many basic senses does a human have?", "5"),
    ("Which blood type is the universal donor?", "O"),
    # History
    ("In what year did World War Two end?", "1945"),
    ("In what year did World War One begin?", "1914"),
    ("Who built the pyramids of Giza?", "Ancient Egyptians"),
    ("In which country is the Eiffel Tower?", "France"),
    ("In which city is the Colosseum?", "Rome"),
    ("Who was the first person to walk on the Moon?", "Neil Armstrong"),
    ("In what year did humans first land on the Moon?", "1969"),
    ("Who painted the Mona Lisa?", "Leonardo da Vinci"),
    ("Who wrote the play Hamlet?", "Shakespeare"),
    ("In which country is the Great Wall?", "China"),
    ("In what year was Constantinople conquered?", "1453"),
    ("Who conquered Constantinople?", "Mehmed the Conqueror"),
    ("What is the oldest pyramid in Egypt?", "Pyramid of Djoser"),
    ("Which pharaoh is famous for his golden mask?", "Tutankhamun"),
    ("In which country is Petra?", "Jordan"),
    ("In which country is Palmyra?", "Syria"),
    ("What is one of the oldest continuously inhabited cities?", "Damascus"),
    # Sport
    ("How many players does a football team have on the pitch?", "11"),
    ("Every how many years is the football World Cup held?", "4"),
    ("In which sport is a knockout used?", "Boxing"),
    ("How many rings are on the Olympic logo?", "5"),
    ("In which country did judo originate?", "Japan"),
    ("How many minutes is a football match?", "90"),
    ("What is the most popular sport in the world?", "Football"),
    ("How many players does a basketball team have on court?", "5"),
    # Food
    ("Which country did pizza come from?", "Italy"),
    ("What is the main ingredient in sushi?", "Rice"),
    ("Which fruit is wine made from?", "Grapes"),
    ("Which vegetable makes you cry when you cut it?", "Onion"),
    ("Which country did the croissant come from?", "France"),
    # Maths and numbers
    ("What is 7 times 8?", "56"),
    ("What is 100 minus 37?", "63"),
    ("How many days are in a leap year?", "366"),
    ("How many days are in a week?", "7"),
    ("How many months are in a year?", "12"),
    ("How many minutes are in an hour?", "60"),
    ("How many seconds are in a minute?", "60"),
    ("How many hours are in a day?", "24"),
    ("What is the smallest prime number?", "2"),
    ("What is the square root of 144?", "12"),
    # Language and literature
    ("How many letters are in the Arabic alphabet?", "28"),
    ("How many letters are in the English alphabet?", "26"),
    ("What is the most spoken native language in the world?", "Chinese"),
    ("What is the official language of Brazil?", "Portuguese"),
    ("Who wrote Alice in Wonderland?", "Lewis Carroll"),
    ("Who wrote Pride and Prejudice?", "Jane Austen"),
    # Technology
    ("Who co-founded Apple with Steve Wozniak?", "Steve Jobs"),
    ("What does WWW stand for in web addresses?", "World Wide Web"),
    ("In what year was the first iPhone released?", "2007"),
    ("Who co-founded Microsoft with Paul Allen?", "Bill Gates"),
    ("Which programming language is named after a snake?", "Python"),
    # Art, film and music
    ("How many strings does a normal guitar have?", "6"),
    ("How many keys does a standard piano have?", "88"),
    ("Who is known as the King of Pop?", "Michael Jackson"),
    ("In which city is the Louvre museum?", "Paris"),
    ("What is the smallest four-string instrument in an orchestra?", "Violin"),
    # General knowledge
    ("What is the national animal of Australia?", "Kangaroo"),
    ("What is the currency of Japan?", "Yen"),
    ("What is the currency of the United Kingdom?", "Pound sterling"),
    ("How many sides does a triangle have?", "3"),
    ("How many sides does a square have?", "4"),
    ("How many sides does a hexagon have?", "6"),
    ("What colour is an emerald?", "Green"),
    ("What colour is a ruby?", "Red"),
    ("How many seasons are in a year?", "4"),
    ("What is the coldest season?", "Winter"),
    ("How many stars are on the European Union flag?", "12"),
    ("In which country is Venice?", "Italy"),
    ("Which sea separates Europe from Africa?", "Mediterranean"),
    ("How many countries are in the European Union?", "27"),
    ("What is the capital of the UAE?", "Abu Dhabi"),
    ("What is the capital of Saudi Arabia?", "Riyadh"),
    ("What is the capital of Jordan?", "Amman"),
    ("What is the capital of Lebanon?", "Beirut"),
    ("What is the capital of Iraq?", "Baghdad"),
    ("What is the capital of Morocco?", "Rabat"),
    ("What is the capital of Tunisia?", "Tunis"),
    ("What is the capital of Algeria?", "Algiers"),
    ("What is the capital of Sudan?", "Khartoum"),
    ("What is the capital of Yemen?", "Sanaa"),
    ("What is the capital of Oman?", "Muscat"),
    ("What is the capital of Qatar?", "Doha"),
    ("What is the capital of Kuwait?", "Kuwait City"),
    ("What is the capital of Bahrain?", "Manama"),
    ("What is the capital of Palestine?", "Jerusalem"),
    ("What is the capital of Libya?", "Tripoli"),
    ("What is the capital of Mauritania?", "Nouakchott"),
    ("What is the capital of Somalia?", "Mogadishu"),
    ("What is the capital of Djibouti?", "Djibouti City"),
    ("What is the capital of Comoros?", "Moroni"),
    ("How many Arab countries are there?", "22"),
    ("What is the deepest point in the oceans?", "Mariana Trench"),
    ("How many surahs are in the Quran?", "114"),
    ("What is the longest surah in the Quran?", "Al-Baqarah"),
    ("What is the shortest surah in the Quran?", "Al-Kawthar"),
    ("In which month do Muslims fast?", "Ramadan"),
    ("How many pillars of Islam are there?", "5"),
    ("What was the first surah revealed?", "Al-Alaq"),
    ("How many parts (juz) are in the Quran?", "30"),
    ("In which city was Prophet Muhammad born?", "Mecca"),
    ("To which city did Prophet Muhammad migrate?", "Medina"),
    ("How many Rightly Guided Caliphs were there?", "4"),
    ("Who was the first Rightly Guided Caliph?", "Abu Bakr"),
    ("What was the capital of the Umayyad Caliphate?", "Damascus"),
    ("What was the capital of the Abbasid Caliphate?", "Baghdad"),
    ("Who led the Muslims at the Battle of Hattin?", "Saladin"),
    ("Which river flows through Damascus?", "Barada"),
    ("What is the highest mountain in Syria?", "Mount Hermon"),
    ("How many governorates does Syria have?", "14"),
    ("Which sea does Syria overlook?", "Mediterranean"),
    ("Who is the famous Syrian poet Nizar?", "Nizar Qabbani"),
    ("What is the oldest university still operating?", "University of al-Qarawiyyin"),
    ("In which country is the University of al-Qarawiyyin?", "Morocco"),
    ("Which Egyptian writer won the Nobel Prize in Literature?", "Naguib Mahfouz"),
    ("What is the largest city in the world by population, roughly?", "Tokyo"),
    ("What is the longest bridge in the world, roughly?", "Danyang Kunshan Grand Bridge"),
    ("What is the unit of force?", "Newton"),
    ("What is the unit of energy?", "Joule"),
    ("How many electrons does a hydrogen atom have?", "1"),
    ("Who invented the aeroplane with his brother?", "Wright brothers"),
    ("How many old gates does Damascus have?", "7"),
    ("What is the capital of Aleppo Governorate?", "Aleppo"),
    ("What is the capital of Latakia Governorate?", "Latakia"),
    ("How many colours are on the Syrian flag?", "3"),
    ("In which month does spring begin in the northern hemisphere?", "March"),
    ("What drink is made from coffee beans?", "Coffee"),
    ("What is the main dish made from chickpeas in Syria and Lebanon?", "Hummus"),
    ("What is the largest flower in the world, roughly?", "Rafflesia"),
    ("What temperature unit is used in most of the world?", "Celsius"),
    ("What percentage of the human body is water, roughly?", "60"),
    ("How many passengers were on the Titanic, roughly?", "2224"),
    ("Who wrote One Thousand and One Nights?", "Unknown"),
    ("What is Naguib Mahfouz's famous trilogy called?", "The Cairo Trilogy"),
    ("What is the capital of Ireland?", "Dublin"),
    ("What is the capital of Iceland?", "Reykjavik"),
    ("What is the capital of Finland?", "Helsinki"),
    ("What is the capital of Denmark?", "Copenhagen"),
    ("What is the capital of Belgium?", "Brussels"),
    ("What is the capital of Switzerland?", "Bern"),
    ("What is the capital of Austria?", "Vienna"),
    ("What is the capital of Poland?", "Warsaw"),
    ("What is the capital of Hungary?", "Budapest"),
    ("What is the capital of the Czech Republic?", "Prague"),
    ("What is the capital of South Korea?", "Seoul"),
    ("What is the capital of Thailand?", "Bangkok"),
    ("What is the capital of Vietnam?", "Hanoi"),
    ("What is the capital of Indonesia?", "Jakarta"),
    ("What is the capital of Malaysia?", "Kuala Lumpur"),
    ("What is the capital of the Philippines?", "Manila"),
    ("What is the capital of Mexico?", "Mexico City"),
    ("What is the capital of Argentina?", "Buenos Aires"),
    ("What is the capital of Chile?", "Santiago"),
    ("What is the capital of Peru?", "Lima"),
    ("What is the capital of South Africa?", "Pretoria"),
    ("What is the capital of Kenya?", "Nairobi"),
    ("What is the capital of Nigeria?", "Abuja"),
    ("What is the capital of Ethiopia?", "Addis Ababa"),
    ("What is the capital of New Zealand?", "Wellington"),
]

# Colours for the terminal
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"

def main():
    print(f"{BOLD}{CYAN}Welcome to the Quiz Game!{RESET}")
    print(f"Number of questions: {len(questions)}")
    print("Type the letter of your answer: A, B, C or D.")
    print("Type 'quit' at any time to stop.\n")

    qs = questions[:]
    random.shuffle(qs)
    all_answers = [answer for _, answer in questions]

    score = 0
    asked = 0
    for q, answer in qs:
        # Build 4 options: the correct answer plus 3 random wrong ones
        wrong = random.sample([a for a in all_answers if a != answer], 3)
        options = wrong + [answer]
        random.shuffle(options)
        correct_letter = "ABCD"[options.index(answer)]

        print(f"{BOLD}{YELLOW}Q{asked + 1}. {q}{RESET}")
        for letter, option in zip("ABCD", options):
            print(f"  {CYAN}{letter}){RESET} {option}")

        user_answer = input("Your answer: ").strip().upper()
        if user_answer == "QUIT":
            break
        asked += 1
        if user_answer == correct_letter:
            print(f"{GREEN}Correct! Well done.{RESET}\n")
            score += 1
        else:
            print(f"{RED}Wrong. The correct answer is {correct_letter}) {answer}{RESET}\n")

    print(f"{BOLD}Game over. Your score: {score} out of {asked}{RESET}")

if __name__ == "__main__":
    main()

