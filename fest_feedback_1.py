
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

print("FEST FEEDBACK CHARACTER FREQUENCY")
print("---------------------------------")

for ch in sorted(char_freq):
    print(ch, ":", char_freq[ch])