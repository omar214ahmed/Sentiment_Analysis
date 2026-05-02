from lingua import Language, LanguageDetectorBuilder
from config import DetectorConfig
from abc import ABC,abstractmethod

class BaseDetector(ABC):
    @abstractmethod
    def detect(self,sentence):
        pass 


class LanguageDetector:


    def __init__(self,confidence_threshold = DetectorConfig.confidence_threshold):

        self.confidence_threshold = confidence_threshold

        self.detector = LanguageDetectorBuilder \
            .from_languages(Language.ARABIC, Language.ENGLISH) \
            .with_minimum_relative_distance(confidence_threshold) \
            .build()


    def detect(self,sentence):
        language = self.detector.detect_language_of(sentence) 

        if language is None :
            raise ValueError("Could not detect language — must be Arabic or English")
        

        return self.mapping(language)



    def mapping(self,language):
        mapping = {
            Language.ARABIC : "arabic",
            Language.ENGLISH : "english"
        }

        if language not in mapping :
            raise ValueError(f"Unsupported language detected: {language}")
        

        return mapping[language]

