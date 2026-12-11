"""Offline tests for configuration validation in the NEET question pipeline."""
import pytest
import DEBERT_NEET.validator as validator_module
from DEBERT_NEET.validator import QuestionValidator, TopicPriorityModel

RECORDS = [
    {"subject": "Biology", "chapter": "Cell", "year": 2022, "difficulty": "Easy"},
    {"subject": "Biology", "chapter": "Cell", "year": 2023, "difficulty": "Medium"},
    {"subject": "Biology", "chapter": 2024, "difficulty": "Hard"},
]

@pytest.mark.parametrize("kwargs, message", [
    ({"half_life": 0}, "half_life"),
    ({"half_life": -1}, "half_life"),
    ({"half_life": float("nan")}, "half_life"),
    ({"w_repetition": -1}, "Weights"),
    ({"w_overdue": -1}, "Weights"),
    ({"w_repetition": 0, "w_overdue": 0}, "Weights"),
    ({"trend_threshold": -0.1}, "trend_threshold"),
    ({"importance_quantile": -0.1}, "importance_quantile"),
    ({"importance_quantile": 1.1}, "importance_quantile"),
    ({"min_absent_years": -1}, "min_absent_years"),
    ({"max_absent_years": 0}, "max_absent_years"),
    ({"max_absent_years": 1}, "max_absent_years"),
    ({"boost_cutoff_years": 1}, "boost_cutoff_years"),
    ({"min_topic_samples": 0}, "min_topic_samples"),
])
def test_topic_priority_model_rejects_invalid_configuration(kwargs, message):
    with pytest.raises(ValueError, match=message):
        TopicPriorityModel(RECORDS, **kwargs)

def test_topic_priority_model_accepts_valid_configuration():
    model = TopicPriorityModel(RECORDS, target_year=2025, half_life=1,
        min_absent_years=0, max_absent_years=1, boost_cutoff_years=1,
        importance_quantile=1, w_repetition=0, w_overdue=1,
        trend_threshold=0, min_topic_samples=1)
    assert model.rank()

@pytest.mark.parametrize("threshold", [-0.1, 1.1, float("nan"), float("inf")])
def test_question_validator_rejects_invalid_similarity_threshold(monkeypatch, threshold):
    monkeypatch.setattr(validator_module, "SentenceTransformer", None)
    with pytest.raises(ValueError, match="similarity_threshold"):
        QuestionValidator(processed_bank_path=None, similarity_threshold=threshold)

def test_question_validator_accepts_similarity_threshold_boundaries(monkeypatch):
    monkeypatch.setattr(validator_module, "SentenceTransformer", None)
    assert QuestionValidator(processed_bank_path=None, similarity_threshold=0).similarity_threshold == 0
    assert QuestionValidator(processed_bank_path=None, similarity_threshold=1).similarity_threshold == 1
