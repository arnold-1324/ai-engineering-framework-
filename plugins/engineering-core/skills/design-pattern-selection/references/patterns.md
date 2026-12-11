# Pattern decision matrix

Use only a row matching a demonstrated problem. Example: for a payment provider with incompatible request types, adapt its interface rather than leaking its types into checkout.

| Pattern | Prerequisite / example | Simpler alternative | Cost / anti-pattern |
|---|---|---|---|
| Factory | vary object construction | constructor | indirection |
| Abstract Factory | families of compatible products | factory function | more types |
| Builder | complex validated construction | named parameters | mutable builder state |
| Strategy | runtime algorithm choice | function or switch | extra dispatch |
| Adapter | incompatible external contract | direct call | mapping maintenance |
| Facade | simplify a genuinely complex subsystem | direct API | hidden capabilities |
| Decorator | composable behavior | single explicit function | ordering complexity |
| Proxy | controlled access or lazy remote operation | direct service | hidden latency |
| Observer | multiple independent listeners | direct callback | ordering and leaks |
| Command | queue or audit actions | method call | extra objects |
| Mediator | complex many-to-many interactions | explicit dependencies | opaque routing |
| State | distinct state-dependent behavior | enum and switch | class proliferation |
| Chain of Responsibility | ordered optional handlers | linear function | ordering ambiguity |
| Repository | domain persistence boundary with real abstraction | DbContext | duplicated ORM |
| Unit of Work | atomic multi-operation persistence | native transaction | duplicate transaction abstraction |
| Specification | reused composable business predicates | inline predicate | translation limitations |
| CQRS | read/write models need different optimization | single model | eventual consistency |
| Saga | cross-service long-running invariant | local transaction | compensation failures |
| Transactional Outbox | atomic DB update and event intent | direct publish if loss tolerable | relay and duplicates |
| Circuit Breaker | repeated dependency failures | timeout and bounded retry | state/tuning |
| Bulkhead | isolate resource contention | bounded shared pool | capacity fragmentation |
| Strangler Fig | incremental legacy migration | direct replacement | dual operation |
| Anti-Corruption Layer | isolate incompatible domain semantics | direct mapping | translation overhead |
