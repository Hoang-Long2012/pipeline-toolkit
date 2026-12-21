"""Call a function when a predicate accepts the value and call details."""


def condition(value, predicate, function, *args, **kwargs):
	"""Call ``function`` when ``predicate`` accepts the value and call details.

	The predicate receives ``value``, ``function``, the positional arguments as a
	tuple, and the keyword arguments as a dictionary. When it returns a truthy
	value, ``function`` is called with ``value`` followed by ``args`` and
	``kwargs``. Otherwise, ``value`` is returned unchanged.

	Args:
		value: The value passed to the predicate and, when accepted, the function.
		predicate: A callable that decides whether to call ``function``.
		function: The callable to invoke when the predicate returns a truthy value.
		args: Additional positional arguments passed to ``function``.
		kwargs: Additional keyword arguments passed to ``function``.

	Returns:
		The function result when the predicate is truthy, or ``value`` otherwise.

	Raises:
		TypeError: If ``predicate`` or ``function`` is not callable.
	"""
	if not callable(predicate):
		raise TypeError("predicater is not callable.")
	if not callable(function):
		raise TypeError("function is not callable.")
	if predicate(value, function, args, kwargs):
		return function(value, *args, **kwargs)
	return value
