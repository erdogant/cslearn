"""Import compatibility tests for cslearn.

These tests only validate that cslearn correctly re-exports bnlearn's API
surface and supports the intended import patterns.
"""


def test_import_cslearn_as_bn_exposes_bnlearn_api():
    import cslearn as bn

    # Smoke-check a few public attributes expected by users.
    assert hasattr(bn, "import_DAG")
    assert hasattr(bn, "structure_learning")


def test_backward_compatible_import_alias():
    from cslearn import cslearn as bn_alias

    # cslearn alias should point to the underlying bnlearn module.
    assert bn_alias.__name__ == "bnlearn"
