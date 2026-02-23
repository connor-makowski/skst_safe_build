from skst_safe_build import has_command, use_scikit_build_core

def test_has_command():
    assert has_command("python") == True, "Python should be found"

if use_scikit_build_core:
    print("Using scikit_build_core for building")
else:
    print("Using setuptools for building")