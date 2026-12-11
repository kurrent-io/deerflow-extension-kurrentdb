from types import SimpleNamespace

import pytest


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
