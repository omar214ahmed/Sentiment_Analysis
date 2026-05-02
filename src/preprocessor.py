from abc import ABC ,abstractmethod
import re
import nltk
import string
from nltk.tokenize import word_tokenize,sent_tokenize
from nltk.corpus import stopwords
from nltk import ISRIStemmer
from nltk.stem import WordNetLemmatizer      
from nltk.tag import pos_tag     
from nltk.corpus import wordnet


class BasePreprocessor(ABC):
    @abstractmethod
    def preprocessing(self,sentence):
        pass

           
class EnglishPreprocessor(BasePreprocessor):


    def __init__(self):
        self.punctuation = set(string.punctuation)
        self.lemmatizer  = WordNetLemmatizer()
        self.stop_word  =  set(stopwords.words("english"))

    def preprocessing(self, sentence):
         
        stop_word = self.stop_word.copy()
        stop_word.remove('not')
        stop_word.remove('no')
        stop_word.discard("n't")   
        stop_word.discard('nor')
        stop_word.discard('never')
        stop_word.discard('neither')
        stop_word.discard('very')
        stop_word.discard('much')

        sentence = re.sub(r"\W"," ",sentence)
        sentence = re.sub(r"\s[a-z]\s",' ',sentence)
        sentence = re.sub(r'\s+'," ",sentence)

        self.lemmatizer = WordNetLemmatizer()

        sentence = sent_tokenize(sentence)
        new_sentence = []

        for sentence in sentence:
            tokens = word_tokenize(sentence)

            tags =pos_tag(tokens)

            new_tokens= [
                        self.lemmatizer.lemmatize(word.lower(),self.get_pos(tag))
                        for word, tag in tags
                        if word.lower() not in self.stop_word
                        and word not in self.punctuation
                        and not word.isdigit()
                        and len(word)>2
                    ]
            
            new_sentence.append(" ".join(new_tokens))

        return " ".join(new_sentence)    
               


    def get_pos(self,tag):
        if tag.startswith('J'):
            return wordnet.ADJ
        elif tag.startswith('V'):
            return wordnet.VERB
        elif tag.startswith('R'):
            return wordnet.ADV
        elif tag.startswith('N'):
            return wordnet.NOUN
        return wordnet.NOUN


class ArabicPreprocessor(BasePreprocessor):
    def __init__(self,):
        self.stemmer = ISRIStemmer()
        self.stop_words = set(stopwords.words('arabic'))


    def preprocessing(self,sentence):
 

        sentence = re.sub(r'[^\w\s]', ' ',sentence)
        sentence = re.sub(r'[a-zA-Z0-9]', ' ',sentence)
        sentence = re.sub(r'[\u064B-\u065F]', '',sentence)
        sentence = re.sub(r'\s+', ' ',sentence).strip()

        tokens = word_tokenize(sentence)

        
        tokens = [
            self.stemmer.stem(token)
            for token in tokens if token not in self.stop_words
            and len(token)>2
        ]

        return " ".join(tokens)


