import os
from dataclasses import dataclass, field
from dotenv import load_dotenv


load_dotenv()


@dataclass
class ClassifierModelConfig:

    arabic_model_path: str = field(default_factory=lambda: os.getenv("ARABIC_NB_MODEL_PATH"))
    arabic_vectorizer_path: str = field(default_factory=lambda: os.getenv("ARABIC_NB_VECTORIZER_PATH"))

    english_model_path: str = field(default_factory=lambda: os.getenv("ENGLISH_XGB_MODEL_PATH"))
    english_vectorizer_path: str = field(default_factory=lambda: os.getenv("ENGLISH_XGB_VECTORIZER_PATH"))

@dataclass
class DetectorConfig:
    confidence_threshold: float = 0.80

@dataclass
class ValidatorConfig:
    min_words: int = 2 