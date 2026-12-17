import pytest
from src.netgeo.core.exceptions import (
    NetGeoError,
    SecurityScopeError,
    InvalidTargetError,
    ValidationError,
)


def test_netgeo_error_default_behavior():
    err = NetGeoError("Target out of bounds")

    assert err.message == "Target out of bounds"
    assert err.context == {}
    assert str(err) == "Target out of bounds"
    assert isinstance(err, Exception)


def test_security_scope_error_payload():
    malicious_ip = "127.0.0.1"
    evidence = {"ip": malicious_ip, "threat": "SSRF_ATTEMPT"}

    err = SecurityScopeError("Target is out of scope!", context=evidence)

    assert err.message == "Target is out of scope!"
    assert err.context == evidence
    assert str(err) == "Target is out of scope!"
    assert isinstance(err, NetGeoError)
    assert isinstance(err, Exception)
    assert repr(err) == f"SecurityScopeError(message={err.message!r}, context={evidence!r})"
