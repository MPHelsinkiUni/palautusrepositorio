from matchers import All, And, HasAtLeast, HasFewerThan, PlaysIn, Or

class QueryBuilder:
    def __init__(self, matchers=None):
        self._matchers = list(matchers) if matchers else []

    def _with(self, matcher):
        return QueryBuilder([*self._matchers, matcher])

    def plays_in(self, team):
        return self._with(PlaysIn(team))

    def has_at_least(self, value, attr):
        return self._with(HasAtLeast(value, attr))

    def has_fewer_than(self, value, attr):
        return self._with(HasFewerThan(value, attr))

    def one_of(self, *queries):
        matchers = [
            query.build() if isinstance(query, QueryBuilder) else query
            for query in queries
        ]
        return self._with(Or(*matchers))

    def build(self):
        if not self._matchers:
            return All()

        return And(*self._matchers)