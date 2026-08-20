from metrics import accuracy_score, consistency_score, similarity

def test_similarity_exact_match():
    assert similarity("Paris", "Paris") == 1.0

def test_accuracy_without_reference():
    assert accuracy_score("anything", "") == 1.0

def test_consistency():
    assert consistency_score(["a", "a", "a"]) == 1.0
    assert consistency_score(["a", "b", "a"]) == round(2/3, 3)
