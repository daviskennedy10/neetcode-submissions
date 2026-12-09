class Solution:
    def customSortString(self, order: str, s: str) -> str:
        mapper = Counter(s)

        order_setter = set(order)
        valid = []
        for i in range(len(order)):
            if order[i] in mapper:
                for z in range(mapper[order[i]]):
                    valid.append(order[i])
        for j in s:
            if j not in order_setter:
                valid.append(j)
        return "".join(valid)
