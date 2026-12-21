import string

text = "Злых людей нет на свете. Есть только люди несчастливые."

text = text.lower()

# Удаляем все знаки препинания
text = text.translate(str.maketrans('', '', string.punctuation))

text = text.split()
print(text)
