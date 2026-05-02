from validator import InputValidator
from language_detector import BaseDetector
from preprocessor import BasePreprocessor
from classifier import BaseClassifier


class SentimentPipeline:

    def __init__(self, validator: InputValidator, detector: BaseDetector,
                 preprocessors: dict, classifiers: dict):
        self.validator     = validator
        self.detector      = detector
        self.preprocessors = preprocessors
        self.classifiers   = classifiers

    def run(self, sentence: str) -> str:

        if not self.validator.is_valid(sentence):
            raise ValueError("Invalid input — must be at least 2 words and contain letters only")

        lang = self.detector.detect(sentence)

        cleaned = self.preprocessors[lang].preprocessing(sentence)

        result = self.classifiers[lang].predict(cleaned)

        return result