from abc import ABC,abstractmethod 
from config import ClassifierModelConfig
import joblib

class BaseClassifier(ABC):
    @abstractmethod
    def predict(self,sentence):
        pass


class EnglishClassifier(BaseClassifier):

    def __init__(self,config:ClassifierModelConfig):
           self.model = joblib.load(config.english_model_path)
           self.vectorizer = joblib.load(config.english_vectorizer_path)


    def predict(self, sentence):
         vector = self.vectorizer.transform([sentence])

         prediction = self.model.predict(vector) 

         if prediction[0] == 0:
            return "Negative"
         elif prediction[0] == 1:
            return "Neutral"
         else:
            return "Positive"
         
class ArabicClassifier(BaseClassifier):

    def __init__(self, config: ClassifierModelConfig):
        self.model      = joblib.load(config.arabic_model_path)
        self.vectorizer = joblib.load(config.arabic_vectorizer_path)

    def predict(self, sentence: str) -> str:
        vector     = self.vectorizer.transform([sentence])
        prediction = self.model.predict(vector)

        if prediction[0] == 0:   return "Negative"
        else:                    return "Positive"
