from config import ClassifierModelConfig, DetectorConfig, ValidatorConfig
from validator import InputValidator
from language_detector import LanguageDetector
from preprocessor import ArabicPreprocessor, EnglishPreprocessor
from classifier import ArabicClassifier, EnglishClassifier
from pipeline import SentimentPipeline

def main():
    # 1. instantiate configs first
    validator_config  = ValidatorConfig()
    detector_config   = DetectorConfig()
    classifier_config = ClassifierModelConfig()

    # 2. pass the values not the class
    validator = InputValidator(min_words=validator_config.min_words)
    detector  = LanguageDetector(confidence_threshold=detector_config.confidence_threshold)

    preprocessors = {
        "arabic":  ArabicPreprocessor(),
        "english": EnglishPreprocessor()
    }

    classifiers = {
        "arabic":  ArabicClassifier(classifier_config),
        "english": EnglishClassifier(classifier_config)
    }

    pipeline = SentimentPipeline(validator, detector, preprocessors, classifiers)

    print("Sentiment Analysis — type 'exit' to quit\n")

    while True:
        sentence = input("Enter a sentence: ").strip()

        if sentence.lower() == "exit":
            break

        try:
            result = pipeline.run(sentence)
            print(f"Sentiment: {result}\n")

        except ValueError as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()