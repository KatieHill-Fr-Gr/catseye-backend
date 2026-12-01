import pytest
from text_analysis.services import match_terms_in_text

# Create your tests here.

text = 'This is a text to analyse. It contains several words, and some of them may match terms in a termbase.'
translation = 'Ceci est un text à analyser. Il contient plusieurs mots,  et certains d\'entre eux peuvent correspondre à des termes dans une base de termes.'

termbase = {
    "analyse" : "analyser",
        "text" : "texte",
        "words" : "mots",
        "match" : "correspondre",
                }

def test_match_terms_in_text():
    
    assert match_terms_in_text(text, translation, termbase) == ['text']
    
    
def test_failure():
    translation = 'Ceci est un texter à analyser. Il contient plusieurs mots,  et certains d\'entre eux peuvent correspondre à des termes dans une base de termes.'

    assert match_terms_in_text(text, translation, termbase) == ['text']