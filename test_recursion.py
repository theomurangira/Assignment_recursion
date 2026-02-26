import pytest
from recursion import string_reverse, nested_sum, path_exists

# --- Tests for Problem 1: String Reverse ---

def test_string_reverse_basic():
    assert string_reverse("python") == "nohtyp"

def test_string_reverse_single_char():
    assert string_reverse("a") == "a"

def test_string_reverse_empty():
    assert string_reverse("") == ""


# --- Tests for Problem 2: Nested Sum ---

def test_nested_sum_flat():
    assert nested_sum([1, 2, 3, 4]) == 10

def test_nested_sum_deeply_nested():
    assert nested_sum([10, [20, [30]], 40]) == 100

def test_nested_sum_with_empty_lists():
    assert nested_sum([1, [], [2, []], 3]) == 6


# --- Tests for Problem 3: Path Exists (Graph Traversal) ---

@pytest.fixture
def sample_graph():
    return {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['E'],
        'D': ['E'],
        'E': ['F'],
        'F': [],
        'G': ['H'],
        'H': []
    }

def test_path_exists_true(sample_graph):
    # Path: A -> B -> D -> E -> F
    assert path_exists(sample_graph, 'A', 'F') is True

def test_path_exists_false(sample_graph):
    # G and H are isolated from A
    assert path_exists(sample_graph, 'A', 'H') is False

def test_path_exists_cycle():
    # Ensure recursion doesn't hit infinite loop on cycles
    cyclic_graph = {'A': ['B'], 'B': ['A']}
    assert path_exists(cyclic_graph, 'A', 'C') is False