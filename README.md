# Atlas task selection

- `select_tasks(tasks)` defaults to `incomplete` and returns unfinished tasks in their original order.
- To include completed and unfinished tasks, use `select_tasks(tasks, "all")`; all tasks are returned in their original order.
- Selection changes only the returned view. It does not modify or delete stored task records.
