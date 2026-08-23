from snapshotpy import apply_patch, diff, reverse_patch


def test_reverse_patch():
    a = {"name": "Alice", "age": 30}
    b = {"name": "Alice", "age": 31, "city": "NY"}
    
    p = diff(a, b)
    c = apply_patch(p, a)
    assert c == b
    
    rev_p = reverse_patch(p)
    d = apply_patch(rev_p, b)
    assert d == a
