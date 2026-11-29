from gene_budget.formal import make_certificate, verify_monotonicity_grid


def test_certificate_is_stable_shape():
    c=make_certificate(verify_monotonicity_grid(steps=20),{"run":"test"})
    assert len(c["sha256"])==64 and c["schema"].endswith("v1")
