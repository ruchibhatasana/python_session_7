
feedback = """
The college fest was amazing and full of exciting activities.
The decoration was beautiful and the music made everyone happy.
I enjoyed the dance competition and the creative art exhibition.
The food stalls offered delicious snacks and refreshing drinks.
The volunteers were helpful and the teachers managed everything perfectly.
I loved meeting new friends and participating in fun games.
The photography competition was interesting and full of creativity.
The stage performances were energetic and entertaining.
The entire event created wonderful memories for every visitor.
I am excited to attend this college fest again next year.
"""

char_freq = {}

for ch in feedback:
    if ch.isalpha():
        if ch in char_freq:
            char_freq[ch] += 1
        else:
            char_freq[ch] = 1

print("CHARACTER FREQUENCY")
print("-------------------")

for ch in sorted(char_freq):
    print(ch, ":", char_freq[ch])

clean_feedback = feedback.replace(".", "")
clean_feedback = clean_feedback.replace(",", "")
clean_feedback = clean_feedback.replace("!", "")
clean_feedback = clean_feedback.replace("?", "")

words = clean_feedback.split()

word_freq = {}

for word in words:
    word = word.lower()

    if word in word_freq:
        word_freq[word] += 1
    else:
        word_freq[word] = 1

print("\nREPEATED WORDS")
print("-------------------")

for word, frequency in sorted(word_freq.items()):
    if frequency >= 2:
        print(word, ":", frequency)

def analyse(text):

    clean_text = text.replace(".", "")
    clean_text = clean_text.replace(",", "")
    clean_text = clean_text.replace("!", "")
    clean_text = clean_text.replace("?", "")

    words = clean_text.split()

    if len(words) == 0:
        print("No words found")
        return

    word_freq = {}

    for word in words:
        word = word.lower()

        if word in word_freq:
            word_freq[word] += 1
        else:
            word_freq[word] = 1

    top_word = ""
    highest_count = 0

    for word, frequency in word_freq.items():

        if frequency > highest_count:
            highest_count = frequency
            top_word = word

    print("Total words:", len(words))
    print("Unique words:", len(word_freq))
    print("Top word:", top_word, "-", highest_count, "times")

print("\nTEXT ANALYSIS")
print("-------------------")

user_text = input("Enter your text: ")
analyse(user_text)

print("\nTEST 1: Empty text")
analyse("")

print("\nTEST 2: Great food, great music, great crowd!")
analyse("Great food, great music, great crowd!")

print("\nTEST 3: My own comment")
analyse("The college fest was amazing and the college music was wonderful.")


# OUTPUT:
#
# TEST 1: Empty text
# No words found
#
# TEST 2: Great food, great music, great crowd!
# Total words: 6
# Unique words: 4
# Top word: great - 3 times
#
# TEST 3: My own comment
# Total words: 11
# Unique words: 9
# Top word: the - 2 times
