"""A small functional pipeline toolkit for Python.

Build reusable, editable pipelines that execute ordinary Python callables asynchronously in worker threads.

## Core components

<div class="grid cards core-components" markdown>

-   [`Pipeline`](api/Pipeline.md)

    Execute callable steps sequentially in a worker thread with support for stopping, skipping, waiting, and rerunning pipelines.

-   [`Group`](api/Group.md)

    Manage a collection of pipelines or sub-groups with support for collective execution, control, and container operations.

-   [`Checkpoint`](api/Checkpoint.md)

    Store values and provide a synchronization point for coordinating pipeline execution.

-   [`Stack`](api/Stack.md)

    A simple LIFO container with optional maximum capacity, useful for storing pipeline results and errors.

</div>

## Functional utilities

<div class="grid cards functional-utilities" markdown>

-   [`chain`](api/chain.md)

    Run callables or configured steps in sequence.

-   [`compose`](api/compose.md)

    Create a callable from functions applied in sequence.

-   [`condition`](api/condition.md)

    Call a function when a predicate accepts the value and call details.

-   [`context_executor`](api/context_executor.md)

    Run a function with a value inside a context manager.

-   [`flow`](api/flow.md)

    Run functions in sequence and yield each result.

-   [`forward`](api/forward.md)

    Pass a value to a selected function argument.

-   [`mut`](api/mut.md)

    Apply a side effect to an object and return that object.

-   [`tap`](api/tap.md)

    Apply a side effect to a copy and return the original value.

-   [`pipe`](api/pipe.md)

    Create [`step`](api/step.md) objects with configured arguments.

-   [`repeat`](api/repeat.md)

    Repeat a callable step a set number of times.

-   [`step`](api/step.md)

    Store a callable with configured arguments for execution or composition.

</div>

## Example:

```python
from pipeline import Pipeline

def add(x, y):
    return x + y

def multiply(x, y):
    return x * y

pipeline = Pipeline(
    [
        (add, (1,)),
        (multiply, (2,)),
    ]
)

pipeline.run(5)

# Do something

pipeline.wait()

print(pipeline.result)  # 12
```

The value flows through each step sequentially:

```text
5
 ↓
add(5, 1)
 ↓
6
 ↓
multiply(6, 2)
 ↓
12
```
"""
from importlib.metadata import PackageNotFoundError, version

from .chain import chain as chain
from .checkpoint import Checkpoint as Checkpoint
from .compose import compose as compose
from .condition import condition as condition
from .context_executor import context_executor as context_executor
from .flow import flow as flow
from .forward import forward as forward
from .group import Group as Group
from .mut import mut as mut
from .pipe import pipe as pipe
from .pipe import step as step
from .pipeline import Pipeline as Pipeline
from .repeat import repeat as repeat
from .tap import tap as tap

try:
	__version__ = version("pipeline-toolkit")
except PackageNotFoundError:
	__version__ = "0.0.0-dev0"

__author__ = "Hoàng Long"
__all__ = ["Checkpoint", "Group", "Pipeline", "__author__", "__version__", "chain", "compose", "condition", "context_executor", "flow", "forward", "mut", "pipe", "repeat", "step", "tap"]
