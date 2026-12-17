# Query Language

The query language lets you describe player filters as strings instead of
building queries directly in Python. `parse()` converts a query into a matcher
that can be passed to `Statistics.matches()`.

```python
from query_parser import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")

for player in stats.matches(matcher):
    print(player)
```

For the supplied player statistics, this query returns:

```text
Alexis Lafrenière    NYR          17 + 28 = 45
Jonny Brodzinski     NYR          12 + 7  = 19
Adam Fox             NYR          10 + 51 = 61
```

## Syntax

Queries contain one or more conditions combined with lowercase `and` and
`or`. The supported forms are:

| Condition | Meaning |
| --- | --- |
| `team = XXX` | Player's team is exactly `XXX`. |
| `goals >= 10` | Player has at least 10 goals. |
| `assists < 20` | Player has fewer than 20 assists. |

Numeric comparisons accept the `goals`, `assists`, and `points` attributes.
Values are non-negative integers. Team names and keywords are case-sensitive;
keywords must be lowercase. Whitespace is optional around operators, so
`team=NYR` is also valid.

`and` binds more tightly than `or`. For example:

```text
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

is interpreted as:

```text
(team = PHI and assists >= 10 and goals < 10)
or
(team = EDM and points >= 50)
```

The grouping and precedence rules are shown below:

```mermaid
flowchart TD
    Query[Query] --> OrGroups[OR-separated groups]
    OrGroups --> AndGroup1[AND group]
    OrGroups --> AndGroup2[AND group]
    AndGroup1 --> Condition1[Condition]
    AndGroup1 --> Condition2[Condition]
    AndGroup2 --> Condition3[Condition]
    Condition1 --> Team[team = identifier]
    Condition2 --> Numeric[numeric attribute >= or < integer]
    Condition3 --> Numeric
```

Parentheses, `not`, quoted values, negative numbers, and decimal numbers are
not part of the current syntax. Unsupported or malformed queries raise
`ValueError`; for example, `goals > 10` and `team =` are rejected.

## Implementation

The implementation is split across the parser, builder, matchers, and
statistics layers:

```mermaid
flowchart LR
    Text[Query string] --> Tokenizer[tokenize]
    Tokenizer --> Tokens[Typed tokens]
    Tokens --> Parser[QueryParser]
    Parser --> Conditions[Validated conditions]
    Conditions --> Builder[QueryBuilder]
    Builder --> Matcher[Existing matcher objects]
    Matcher --> Matches[Statistics.matches]
    Matches --> Players[Matching players in input order]
```

- `src/query_parser.py` tokenizes identifiers, integer values, operators, and
  boolean keywords. `QueryParser` validates the grammar, collects each `and`
  group, and separates groups at `or`. Parsing consumes the entire input, so
  extra trailing tokens are not silently ignored.
- Each condition is translated through the public `QueryBuilder` methods:
  `plays_in`, `has_at_least`, and `has_fewer_than`. Conditions in one group are
  chained together; multiple groups are combined with `one_of`.
- `src/query_builder.py` constructs the existing matcher objects. The parser
  does not implement player matching itself.
- `src/matchers.py` evaluates the predicates and boolean combinations.
  `src/statistics.py` applies the resulting matcher to each player and returns
  matches in their original order.

The query's path through those layers is illustrated here:

```mermaid
sequenceDiagram
    participant User
    participant Parser as query_parser.parse
    participant Builder as QueryBuilder
    participant Matcher as Existing matchers
    participant Stats as Statistics.matches
    User->>Parser: parse(query string)
    Parser->>Parser: tokenize and validate
    Parser->>Builder: build each AND group
    Parser->>Builder: combine OR groups with one_of
    Builder-->>Parser: matcher
    Parser-->>User: matcher
    User->>Stats: matches(matcher)
    Stats->>Matcher: test each player
    Stats-->>User: matching players
```