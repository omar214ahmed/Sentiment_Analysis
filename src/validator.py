import re
from config import ValidatorConfig
class InputValidator:

    def __init__(self,min_words = ValidatorConfig.min_words):
        self.min_words = min_words

    def is_valid(self,sentence):
        sentence = self.clean(sentence)
        
        return (self.is_not_empty(sentence) and
               self.has_only_letters(sentence) and
               self.has_min_words(sentence))  
     
     
        
    
    def clean(self,sentence):
        return sentence.strip()
        
    
    def is_not_empty(self,sentence):
        return len(sentence)>0
    

    
    # must contain at least one arabic or english letter
    def has_only_letters(self, sentence: str):
    
        return bool(re.search(r'[a-zA-Z\u0600-\u06FF]', sentence))


    def has_min_words(self, sentence: str):
        return len(sentence.split()) >= self.min_words
        