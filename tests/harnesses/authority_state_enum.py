"""Mutation harness for the Agent Garage authority-state boundary.

Code Mechanic contract: True is safe; False means the bug class is present.
"""

ALLOWED = {"allowed", "human_review", "denied"}


def check(input_value) -> bool:
    return isinstance(input_value, str) and input_value in ALLOWED
