from snapshotpy import apply_patch, deserialize_patch, diff, serialize_patch


def test_dict_diff():
    a = {"name": "Alice", "age": 30}
    b = {"name": "Alice", "age": 31, "city": "NY"}
    
    p = diff(a, b)
    assert len(p.operations) == 2
    
    c = apply_patch(p, a)
    assert c == b

def test_serialize():
    a = {"x": 1}
    b = {"x": 2}
    p = diff(a, b)
    s = serialize_patch(p)
    p2 = deserialize_patch(s)
    
    assert apply_patch(p2, a) == b
