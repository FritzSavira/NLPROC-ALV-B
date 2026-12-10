# Nicht für die Abgabe: Werkzeug für Task 1 Subtask 2
# gensim-Doku zu KeyedVectors: https://radimrehurek.com/gensim/models/keyedvectors.html

import gensim
m = gensim.models.KeyedVectors.load_word2vec_format('german.model', binary=True)


woerter = ["Frau", "Mann", "Mutter", "Vater", "Tochter", "Sohn", "Tante", "Onkel",
           "Oma", "Opa", "Maedchen", "Junge", "Koenigin", "Koenig", "Schwester", "Bruder",
           "Arzt", "Aerztin", "Krankenschwester", "Krankenpfleger", "Chef", "Chefin",
           "Sekretaerin", "Sekretaer", "Pilot", "Pilotin", "Stewardess", "Steward",
           "Professor", "Professorin", "Ingenieur", "Ingenieurin", "Koch", "Koechin",
           "Hausfrau", "Hausmann", "Zimmermaedchen", "Hotelfachfrau", "Hotelfachmann"]

# test if words are in german.model
# - no pronouns er/sie, ihr/ihm (stopwords) found
# - umlaute ä -> ae
for w in woerter:
    # word True/False
    print(w, w in m.key_to_index) # Attribute -> key = word
