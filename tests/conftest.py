import importlib.util
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest


def _expose_host_test_helpers() -> None:
    """The suites subclass DeerFlow's store contract tests and use its router test
    helper, which live in the host's ``backend/tests`` rather than in a package."""
    spec = importlib.util.find_spec("app")
    if spec is None or not spec.submodule_search_locations:
        return
    host_tests = Path(next(iter(spec.submodule_search_locations))).parent / "tests"
    if host_tests.is_dir() and str(host_tests) not in sys.path:
        sys.path.append(str(host_tests))


_expose_host_test_helpers()


@pytest.fixture(autouse=True)
def _auto_user_context(request):
    """Run each test as a default user; opt out with ``@pytest.mark.no_auto_user``."""
    if request.node.get_closest_marker("no_auto_user"):
        yield
        return

    from deerflow.runtime.user_context import reset_current_user, set_current_user

    token = set_current_user(SimpleNamespace(id="test-user-autouse", email="test@local"))
    try:
        yield
    finally:
        reset_current_user(token)
