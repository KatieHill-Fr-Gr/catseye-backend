import re
# from termbases.models import Termbase


text = 'This is a text to analyse. It contains several words, and some of them may match terms in a termbase.'
translation = 'Ceci est un texte à analyser. Il contient plusieurs mots,  et certains d\'entre eux peuvent correspondre à des termes dans une base de termes.'

termbase = {
    "analyse" : "analyser",
    "text" : "texte",
    "words" : "mots",
    "match" : "correspondre",
            }

status = ['found: terms match', 'not found: no match']

def tokenise_text(text: str) -> list:
    """Tokenise the input text into a list of words."""
    return re.findall(r'\w+', text)

def match_terms_in_text(source: str, translation: str, termbase: dict[str,str]) -> list[str]:
    """Match terms from the termbase in the input text."""
    source_words = tokenise_text(source)
    translated_words = tokenise_text(translation)

    unmatched_terms = []

    # for source_term, translated_term in termbase.items():
    #     if source_term in source_words and translated_term not in translated_words:
    #         unmatched_terms.append(source_term)

    unmatched_terms = [
        source_term 
        for source_term, translated_term in termbase.items() 
        if source_term in source_words and translated_term not in translated_words
        ]
                
    return unmatched_terms

    
    if match: 
        return True
    return False


# class TextAnalyzerService:
#     @staticmethod
#     def extract_plain_text_from_lexical(lexical_json):
#         """Extract unformatted text string from Lexical editor JSON structure."""
#         # Helper to traverse Lexical JSON nodes and pull raw string data
#         ...
#         return plain_text

#     @classmethod
#     def analyze_source(cls, source_instance):
#         raw_text = cls.extract_plain_text_from_lexical(source_instance.body)
#         words = re.findall(r'\w+', raw_text)
        
#         word_count = len(words)
#         char_count = len(raw_text)
        
#         # Check against linked termbases
#         # (Assuming source text or project links to a termbase)
#         term_matches = 0
#         if hasattr(source_instance, 'project') and source_instance.project.termbase:
#             terms = source_instance.project.termbase.terms.values_list('term', flat=True)
#             term_matches = sum(1 for term in terms if re.search(r'\b' + re.escape(term) + r'\b', raw_text, re.IGNORECASE))

#         return {
#             "word_count": word_count,
#             "character_count": char_count,
#             "termbase_matches_count": term_matches,
#         }