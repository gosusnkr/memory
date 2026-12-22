"""Adapters render entries into a harness's native format."""

from . import claude_code, prime  # noqa: F401

ADAPTERS = {prime.NAME: prime, claude_code.NAME: claude_code}
