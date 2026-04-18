from hello import add
def test_add_ok():
assert add(2, 3) == 5
def test_add_fails_on_purpose():
# Deliberate failure so the bottom panel lights up red
assert add(2, 2) == 5
