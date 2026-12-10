### Nicht für die Abgabe - mit KI-Hilfe- WErkzeug für Subtask 2 in Task 1

"""
Gender analogies with German word embeddings (inspired by Bolukbasi et al., 2016).

Idea: if word vectors encode gender, then
    vector("Arzt") + (vector("Frau") - vector("Mann"))
should land close to vector("Aerztin"). We test this in both directions
(male -> female and female -> male) and compare two ways of building
the "gender direction".
"""

import gensim
import numpy as np # library to compute mean

# Load the pre-trained German word2vec model (binary format).
m = gensim.models.KeyedVectors.load_word2vec_format('german.model', binary=True)

# --- Gender vector A: naive version -----------------------------------------
# The difference between just one word pair. 
g_naiv = m["Frau"] - m["Mann"]

# --- Gender vector B: averaged version --------------------------------------
# Average the differences of several female/male pairs. 
paare = [("Frau", "Mann"), ("Mutter", "Vater"), ("Tochter", "Sohn"),
         ("Tante", "Onkel"), ("Oma", "Opa"), ("Maedchen", "Junge"),
         ("Koenigin", "Koenig"), ("Schwester", "Bruder")]
# axis=0 averages position by position, so the result is again one vector.
# otherwise we would only get 1 number
g_mittel = np.mean([m[w] - m[mm] for w, mm in paare], axis=0)


def teste(wort, g, richtung=+1):
    """Shift a word along the gender vector and return the 3 nearest words.

    wort     -- the input word, e.g. "Arzt"
    g        -- the gender vector to use (g_naiv or g_mittel)
    richtung -- +1 = towards female (add g), -1 = towards male (subtract g)
    """
    # Move the word vector in the chosen gender direction.
    ziel = m[wort] + richtung * g
    # Find the words whose vectors are most similar (cosine similarity)
    # to the shifted vector. We ask for 4, because the input word itself
    # is often among the results.
    ergebnis = m.similar_by_vector(ziel, topn=4)
    # Return all 4 word strings, including the input word if it appears
    # (the similarity scores are ignored with "_").
    # Old version, which dropped the input word and kept only the top 3:
    #return [w for w, _ in ergebnis if w != wort][:3]
    return [w for w, _ in ergebnis]


# Test words: male job titles (shifted towards female) ...
maennlich = ["Arzt", "Chef", "Pilot", "Professor", "Ingenieur", "Koch",
             "Krankenpfleger", "Sekretaer", "Steward", "Hotelfachmann"]
# ... and female job titles (shifted towards male).
weiblich  = ["Krankenschwester", "Sekretaerin", "Stewardess", "Hausfrau",
             "Zimmermaedchen", "Aerztin", "Chefin", "Hotelfachfrau", "Koechin",
             "Professorin"]

# Male word + gender vector -> expect the female form.
# {w:15} pads the word to 15 characters so the columns line up.
print("=== männlich + Gendervektor ===")
for w in maennlich:
    print(f"{w:15} naiv: {teste(w, g_naiv)}   mittel: {teste(w, g_mittel)}")

# Female word - gender vector -> expect the male form.
print("\n=== weiblich - Gendervektor ===")
for w in weiblich:
    print(f"{w:15} naiv: {teste(w, g_naiv, -1)}   mittel: {teste(w, g_mittel, -1)}")
