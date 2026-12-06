from dataclasses import dataclass

from query_builder import QueryBuilder


@dataclass(frozen=True)
class Token:
    kind: str
    value: str
    position: int


def tokenize(query):
    if not isinstance(query, str):
        raise ValueError("query must be a string")

    tokens = []
    position = 0

    while position < len(query):
        if query[position].isspace():
            position += 1
            continue

        if query.startswith(">=", position):
            tokens.append(Token("OPERATOR", ">=", position))
            position += 2
            continue

        if query.startswith("<=", position):
            tokens.append(Token("OPERATOR", "<=", position))
            position += 2
            continue

        if query.startswith("==", position):
            tokens.append(Token("OPERATOR", "==", position))
            position += 2
            continue

        if query.startswith("!=", position):
            tokens.append(Token("OPERATOR", "!=", position))
            position += 2
            continue

        char = query[position]
        if char in "=<>":
            tokens.append(Token("OPERATOR", char, position))
            position += 1
            continue

        if char.isdigit():
            end = position
            while end < len(query) and query[end].isdigit():
                end += 1
            tokens.append(Token("INTEGER", query[position:end], position))
            position = end
            continue

        if char.isalpha() or char == "_":
            end = position
            while end < len(query) and (
                query[end].isalnum() or query[end] in "_-"
            ):
                end += 1

            value = query[position:end]
            if value == "and":
                kind = "AND"
            elif value == "or":
                kind = "OR"
            else:
                kind = "IDENTIFIER"
            tokens.append(Token(kind, value, position))
            position = end
            continue

        raise ValueError(
            f"invalid character at position {position}: {char}"
        )

    return tokens


class QueryParser:
    def __init__(self, tokens):
        self._tokens = tokens
        self._position = 0

    def _peek(self):
        if self._position >= len(self._tokens):
            return None
        return self._tokens[self._position]

    def _take(self, kind=None):
        token = self._peek()
        if token is None:
            raise ValueError("incomplete query")
        if kind is not None and token.kind != kind:
            raise ValueError(
                f"expected {kind} at position {token.position}, "
                f"found {token.kind}"
            )
        self._position += 1
        return token

    def parse_expression(self):
        if self._peek() is None:
            raise ValueError("query cannot be empty")

        groups = [self.parse_and_group()]
        while self._peek() is not None and self._peek().kind == "OR":
            self._take("OR")
            if self._peek() is None:
                raise ValueError("missing condition after or")
            groups.append(self.parse_and_group())

        if self._peek() is not None:
            raise ValueError(
                f"unexpected token at position {self._peek().position}"
            )

        if len(groups) == 1:
            return groups[0].build()

        return QueryBuilder().one_of(*groups).build()

    def parse_and_group(self):
        conditions = [self.parse_condition()]
        while self._peek() is not None and self._peek().kind == "AND":
            self._take("AND")
            if self._peek() is None:
                raise ValueError("missing condition after and")
            conditions.append(self.parse_condition())

        query = QueryBuilder()
        for condition in conditions:
            if condition[0] == "team":
                query = query.plays_in(condition[1])
            elif condition[1] == "at_least":
                query = query.has_at_least(condition[2], condition[0])
            else:
                query = query.has_fewer_than(condition[2], condition[0])
        return query

    def parse_condition(self):
        token = self._take()

        if token.kind != "IDENTIFIER":
            raise ValueError(
                f"expected condition at position {token.position}"
            )

        if token.value == "team":
            if self._peek() is None:
                raise ValueError("missing team operator")
            operator = self._take("OPERATOR")
            if operator.value != "=":
                raise ValueError(
                    f"unsupported operator at position {operator.position}: "
                    f"{operator.value}"
                )
            team = self._take("IDENTIFIER")
            if team.value in ("and", "or"):
                raise ValueError(
                    f"expected team identifier at position {team.position}"
                )
            return ("team", team.value)

        if token.value not in ("goals", "assists", "points"):
            raise ValueError(
                f"unsupported attribute at position {token.position}: "
                f"{token.value}"
            )

        if self._peek() is None:
            raise ValueError("missing attribute operator")
        operator = self._take("OPERATOR")
        if operator.value not in (">=", "<"):
            raise ValueError(
                f"unsupported operator at position {operator.position}: "
                f"{operator.value}"
            )

        if self._peek() is None:
            raise ValueError("missing integer value")
        value = self._take("INTEGER")
        if operator.value == ">=":
            return (token.value, "at_least", int(value.value))
        return (token.value, "fewer_than", int(value.value))


def parse(query):
    tokens = tokenize(query)
    return QueryParser(tokens).parse_expression()
