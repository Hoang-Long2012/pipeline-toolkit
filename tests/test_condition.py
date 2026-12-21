"""Tests for the condition function."""
import pytest

from pipeline import condition


def test_condition_calls_function_when_predicate_is_true():
	seen = []

	def predicate(value, function, args, kwargs):
		seen.append((value, function, args, kwargs))
		return True

	def add(value, amount, scale=1):
		return (value + amount) * scale

	assert condition(2, predicate, add, 3, scale=4) == 20
	assert seen == [(2, add, (3,), {"scale": 4})]


def test_condition_returns_original_value_when_predicate_is_false():
	called = []

	def function(value):
		called.append(value)
		return value + 1

	value = object()
	assert condition(value, lambda *_: False, function) is value
	assert called == []


@pytest.mark.parametrize(
	("predicate", "function", "message"),
	[
		(None, lambda value: value, "predicater is not callable"),
		(lambda *_: True, None, "function is not callable"),
	],
)
def test_condition_rejects_non_callable_arguments(predicate, function, message):
	with pytest.raises(TypeError, match=message):
		condition(1, predicate, function)
